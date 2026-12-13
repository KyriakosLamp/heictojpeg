import os
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

MAX_WIDTH = 576
MAX_HEIGHT = 768


def _to_rgb(img: Image.Image) -> Image.Image:
    if img.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", img.size, (255, 255, 255))
        if img.mode == "P":
            img = img.convert("RGBA")
        mask = img.split()[-1] if img.mode in ("RGBA", "LA") else None
        bg.paste(img, mask=mask)
        return bg
    return img.convert("RGB")


def _fit_size(w: int, h: int) -> tuple[int, int]:
    if w <= MAX_WIDTH and h <= MAX_HEIGHT:
        return w, h
    scale = min(MAX_WIDTH / w, MAX_HEIGHT / h)
    return int(w * scale), int(h * scale)


def convert_one(src: str, dst: str) -> None:
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with Image.open(src) as img:
        img = ImageOps.exif_transpose(img)
        img = _to_rgb(img)
        new_size = _fit_size(*img.size)
        if new_size != img.size:
            img = img.resize(new_size, Image.LANCZOS)
        img.save(dst, "JPEG", quality=90)


def convert_all(
    work: list[tuple[str, str]],
    on_progress=None,          # callable(current: int, total: int, src: str)
) -> tuple[int, list[tuple[str, str]]]:
    """
    Convert all (src, dst) pairs in work.

    Calls on_progress(i, total, src) after each file attempt.
    Returns (converted_count, errors) where errors = [(src, message), ...].
    """
    total = len(work)
    converted = 0
    errors: list[tuple[str, str]] = []

    for i, (src, dst) in enumerate(work, 1):
        try:
            convert_one(src, dst)
            converted += 1
        except Exception as exc:
            errors.append((src, str(exc)))
        if on_progress:
            on_progress(i, total, src)

    return converted, errors
