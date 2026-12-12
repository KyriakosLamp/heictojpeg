import sys
import os
import ctypes


def get_target_folder() -> str:
    """Return the exe's own directory, or argv[1] if explicitly passed."""
    if len(sys.argv) >= 2:
        path = sys.argv[1].strip('"').strip("'")
        if os.path.isdir(path):
            return os.path.abspath(path)
        msg = f"Not a valid folder:\n{path}"
        ctypes.windll.user32.MessageBoxW(0, msg, "HEIC → JPG Converter", 0x10)
        sys.exit(1)

    # No argument — use the folder the exe lives in
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))
