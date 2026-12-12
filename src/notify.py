import os
import ctypes

MB_OK = 0x0
MB_ICONINFO = 0x40
MB_ICONWARNING = 0x30
LOG_FILENAME = "conversion_errors.log"


def write_error_log(root: str, errors: list[tuple[str, str]]) -> str:
    log_path = os.path.join(root, LOG_FILENAME)
    with open(log_path, "w", encoding="utf-8") as f:
        for src, msg in errors:
            f.write(f"{src}\n  {msg}\n\n")
    return log_path


def show_summary(root: str, found: int, converted: int, skipped: int,
                 errors: list[tuple[str, str]]) -> None:
    if found == 0:
        msg = "No .heic or .heif files were found in the selected folder."
        ctypes.windll.user32.MessageBoxW(0, msg, "HEIC → JPG Converter", MB_ICONINFO)
        return

    lines = [
        f"Found:     {found}",
        f"Converted: {converted}",
        f"Skipped:   {skipped}  (output already existed)",
        f"Failed:    {len(errors)}",
        "",
        "Converted files are saved in '_converted' subfolders",
        "alongside each source folder.",
    ]

    if errors:
        log_path = write_error_log(root, errors)
        lines += ["", f"Error details logged to:\n{log_path}"]
        icon = MB_ICONWARNING
    else:
        icon = MB_ICONINFO

    ctypes.windll.user32.MessageBoxW(
        0, "\n".join(lines), "HEIC → JPG — Done", icon
    )
