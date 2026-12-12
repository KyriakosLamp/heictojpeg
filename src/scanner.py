import os
from collections import defaultdict

HEIC_EXTS = {".heic", ".heif"}
OUTPUT_SUBFOLDER = "_converted"


def scan(root: str) -> dict[str, list[tuple[str, str]]]:
    """
    Recursively find HEIC/HEIF files under root.

    Returns a dict mapping each source directory to a list of
    (source_file_path, output_file_path) tuples.
    """
    groups: dict[str, list[tuple[str, str]]] = defaultdict(list)

    for dirpath, _, filenames in os.walk(root):
        # Skip output subfolders we may have created previously
        if os.path.basename(dirpath) == OUTPUT_SUBFOLDER:
            continue

        for fname in filenames:
            if os.path.splitext(fname)[1].lower() in HEIC_EXTS:
                src = os.path.join(dirpath, fname)
                stem = os.path.splitext(fname)[0]
                out_dir = os.path.join(dirpath, OUTPUT_SUBFOLDER)
                dst = os.path.join(out_dir, f"{stem}_conv.jpg")
                groups[dirpath].append((src, dst))

    return dict(groups)
