# pages/Page_seven.py
import tkinter as tk
from tkinter import ttk
import io
import sys

from pages.data_types.queue import queue


class PageSeven(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        ttk.Label(
            self,
            text="Queue (Simple Output)",
            font=("Helvetica", 20, "bold")
        ).pack(pady=20)

        ttk.Button(
            self,
            text="Run Queue Example",
            command=self.run_example
        ).pack(pady=10)

        ttk.Button(
            self,
            text="← Back to Start",
            command=lambda: controller.show_frame("StartPage")
        ).pack(pady=10)

        self.output = tk.Text(
            self,
            font=("Consolas", 12),
            bg="#1e1e1e",
            fg="#dcdcdc",
            width=90,
            height=26
        )
        self.output.pack(padx=20, pady=20)

    def run_example(self):
        self.output.delete("1.0", "end")

        old_stdout = sys.stdout
        buffer = sys.stdout = io.StringIO()
        try:
            q = queue()

            print("Enqueue some values:")
            for v in [10, 20, 30, 40, 50]:
                q.enqueue(v)
                print(f"  enqueue({v})")

            print("\nDisplay after enqueues:")
            q.display()

            print("\nFront (peek) value:")
            try:
                print(f"  front() -> {q.front()}")
            except Exception as e:
                print(f"  front() -> error: {e}")

            print("\nSearch for present and missing values:")
            for target in [30, 99]:
                found = q.search(target)
                print(f"  search({target}) -> {found}")

            print("\nDequeue twice:")
            for _ in range(2):
                try:
                    q.dequeue()
                    print("  dequeue() -> success")
                except Exception as e:
                    print(f"  dequeue() -> error: {e}")

            print("\nDisplay after dequeues:")
            q.display()

            print("\nQuick analysis run (1000 enqueues, 1 search, 1 dequeue):")
            enq_time, found, srch_time, deq_time, est_mem = q.Analyze()
            print(f"  Enqueue time (1000 items): {enq_time*1e3:.2f} ms")
            print(f"  Search result:             {found} in {srch_time*1e3:.3f} ms")
            print(f"  Dequeue time:              {deq_time*1e6:.1f} µs")
            print(f"  Estimated memory:          ~{est_mem/1024:.2f} KiB (rough estimate)")

        finally:
            sys.stdout = old_stdout

        self.output.insert("1.0", buffer.getvalue())