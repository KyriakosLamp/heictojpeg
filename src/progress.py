"""
Progress window using tkinter (Python stdlib — zero extra installs).
Runs the Tk event loop on the main thread; conversion runs on a worker thread.
"""
import tkinter as tk
from tkinter import ttk
import threading
import queue
import os


# Messages sent from worker → UI
_MSG_PROGRESS = "progress"
_MSG_DONE = "done"


class ProgressWindow:
    def __init__(self, total: int):
        self.total = max(total, 1)
        self._q: queue.Queue = queue.Queue()
        self.result = None          # set by worker before sending done

        self._root = tk.Tk()
        self._root.title("Image Converter")
        self._root.resizable(False, False)
        self._root.protocol("WM_DELETE_WINDOW", lambda: None)  # block close

        # ── layout ──────────────────────────────────────────────────────────
        pad = {"padx": 16, "pady": 6}

        self._title_lbl = tk.Label(
            self._root, text="Converting images…",
            font=("Segoe UI", 11, "bold")
        )
        self._title_lbl.pack(**pad, anchor="w")

        self._file_lbl = tk.Label(
            self._root, text="Scanning…",
            font=("Segoe UI", 9), fg="#555555",
            width=55, anchor="w", wraplength=420
        )
        self._file_lbl.pack(**pad, anchor="w")

        self._bar = ttk.Progressbar(
            self._root, orient="horizontal",
            length=440, mode="determinate", maximum=self.total
        )
        self._bar.pack(padx=16, pady=4)

        self._count_lbl = tk.Label(
            self._root, text=f"0 / {self.total}",
            font=("Segoe UI", 9)
        )
        self._count_lbl.pack(**pad)

        self._root.update_idletasks()
        # Centre on screen
        w, h = 480, 160
        sw = self._root.winfo_screenwidth()
        sh = self._root.winfo_screenheight()
        self._root.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

    # ── called from worker thread ────────────────────────────────────────────

    def update(self, current: int, total: int, src: str):
        self._q.put((_MSG_PROGRESS, current, os.path.basename(src)))

    def finish(self, result: dict):
        self._q.put((_MSG_DONE, result))

    # ── internal event-loop poll ─────────────────────────────────────────────

    def _poll(self):
        try:
            while True:
                msg = self._q.get_nowait()
                if msg[0] == _MSG_PROGRESS:
                    _, current, fname = msg
                    self._bar["value"] = current
                    self._count_lbl.config(text=f"{current} / {self.total}")
                    self._file_lbl.config(text=fname)
                elif msg[0] == _MSG_DONE:
                    self.result = msg[1]
                    self._root.destroy()
                    return
        except queue.Empty:
            pass
        self._root.after(80, self._poll)

    def run_with(self, worker_fn):
        """
        Start worker_fn in a thread, run the Tk loop until worker finishes.
        worker_fn receives this ProgressWindow instance as its only argument.
        """
        t = threading.Thread(target=worker_fn, args=(self,), daemon=True)
        t.start()
        self._root.after(80, self._poll)
        self._root.mainloop()
        t.join()
        return self.result
