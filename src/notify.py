import os
import ctypes

MB_ICONINFO = 0x40
MB_ICONWARNING = 0x30
LOG_FILENAME = "conversion_errors.log"


def _write_log(root: str, errors: list[tuple[str, str]]) -> str:
    path = os.path.join(root, LOG_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        for src, msg in errors:
            f.write(f"{src}\n  {msg}\n\n")
    return path


def show_summary(root: str, result: dict) -> None:
    found      = result["found"]
    converted  = result["converted"]
    skipped    = result["skipped"]
    errors     = result["errors"]

    if found == 0:
        ctypes.windll.user32.MessageBoxW(
            0, "No images were found in the selected folder.",
            "Image Converter", MB_ICONINFO
        )
        return

    lines = [
        f"Found:           {found}",
        f"Already done:    {skipped}  (skipped — output existed)",
        f"Newly converted: {converted}",
        f"Failed:          {len(errors)}",
        "",
        "Output saved in '_converted' subfolders next to each source folder.",
        "Originals are untouched.",
    ]

    if errors:
        log = _write_log(root, errors)
        lines += ["", f"Error log:\n{log}"]
        icon = MB_ICONWARNING
    else:
        icon = MB_ICONINFO

    ctypes.windll.user32.MessageBoxW(
        0, "\n".join(lines), "Image Converter — Done", icon
    )
