import os
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

MAX_WIDTH = 576
MAX_HEIGHT = 768


def _fit_size(w: int, h: int) -> tuple[int, int]:
    """Return (w, h) scaled to fit within MAX_WIDTH x MAX_HEIGHT, no upscale."""
    if w <= MAX_WIDTH and h <= MAX_HEIGHT:
        return w, h
    scale = min(MAX_WIDTH / w, MAX_HEIGHT / h)
    return int(w * scale), int(h * scale)


def convert(src: str, dst: str) -> None:
    """Convert a single HEIC/HEIF file to JPEG. Raises on failure."""
    os.makedirs(os.path.dirname(dst), exist_ok=True)

    with Image.open(src) as img:
        img = ImageOps.exif_transpose(img)

        # Composite transparency onto white before converting to RGB
        if img.mode in ("RGBA", "LA", "P"):
            bg = Image.new("RGB", img.size, (255, 255, 255))
            if img.mode == "P":
                img = img.convert("RGBA")
            bg.paste(img, mask=img.split()[-1] if img.mode in ("RGBA", "LA") else None)
            img = bg
        else:
            img = img.convert("RGB")

        new_size = _fit_size(*img.size)
        if new_size != img.size:
            img = img.resize(new_size, Image.LANCZOS)

        img.save(dst, "JPEG", quality=90)


def convert_all(groups: dict) -> tuple[int, int, int, list[tuple[str, str]]]:
    """
    Convert all files in groups dict.

    Returns (found, converted, skipped, errors) where errors is a list of
    (src_path, error_message) tuples.
    """
    found = sum(len(v) for v in groups.values())
    converted = skipped = 0
    errors: list[tuple[str, str]] = []

    for pairs in groups.values():
        for src, dst in pairs:
            if os.path.exists(dst):
                skipped += 1
                continue
            try:
                convert(src, dst)
                converted += 1
            except Exception as exc:
                errors.append((src, str(exc)))

    return found, converted, skipped, errors
