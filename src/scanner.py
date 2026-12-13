import os
from collections import defaultdict

# All image formats we process
IMAGE_EXTS = {".heic", ".heif", ".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", ".webp"}
OUTPUT_SUBFOLDER = "_converted"


def scan(root: str) -> tuple[list[tuple[str, str]], int]:
    """
    Recursively find all images under root, skipping _converted folders.

    For each source image, the output path is <src_dir>/_converted/<stem>_conv.jpg.
    If that output already exists it is counted as already_done and excluded from
    the returned work list.

    Returns:
        work   - list of (src_path, dst_path) that still need converting
        already_done - count of files whose _conv.jpg already exists
    """
    work: list[tuple[str, str]] = []
    already_done = 0

    for dirpath, dirnames, filenames in os.walk(root):
        # Prune _converted dirs so os.walk never descends into them
        dirnames[:] = [d for d in dirnames if d != OUTPUT_SUBFOLDER]

        images = [f for f in filenames if os.path.splitext(f)[1].lower() in IMAGE_EXTS]
        if not images:
            continue

        out_dir = os.path.join(dirpath, OUTPUT_SUBFOLDER)

        for fname in images:
            stem = os.path.splitext(fname)[0]
            src = os.path.join(dirpath, fname)
            dst = os.path.join(out_dir, f"{stem}_conv.jpg")
            if os.path.exists(dst):
                already_done += 1
            else:
                work.append((src, dst))

    return work, already_done
