import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.cli_or_drop import get_target_folder
from src.scanner import scan
from src.converter import convert_all
from src.progress import ProgressWindow
from src.notify import show_summary


def _worker(win: ProgressWindow, work, already_done, root):
    def on_progress(current, total, src):
        win.update(current, total, src)

    converted, errors = convert_all(work, on_progress=on_progress)

    win.finish({
        "found":     len(work) + already_done,
        "converted": converted,
        "skipped":   already_done,
        "errors":    errors,
        "root":      root,
    })


def main():
    root = get_target_folder()
    work, already_done = scan(root)

    total = len(work)

    if total == 0 and already_done == 0:
        # Nothing at all — show summary directly (no progress window needed)
        show_summary(root, {"found": 0, "converted": 0, "skipped": 0, "errors": []})
        return

    if total == 0:
        # Everything already converted
        show_summary(root, {
            "found": already_done, "converted": 0,
            "skipped": already_done, "errors": [], "root": root
        })
        return

    win = ProgressWindow(total=total)
    result = win.run_with(lambda w: _worker(w, work, already_done, root))
    show_summary(root, result)


if __name__ == "__main__":
    main()
