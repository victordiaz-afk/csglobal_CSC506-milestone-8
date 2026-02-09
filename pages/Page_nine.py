# pages/Page_nine.py
import tkinter as tk
from tkinter import ttk
import io
import sys

from pages.data_types.stack import Stack


class PageNine(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        ttk.Label(
            self,
            text="Stack (Simple Output)",
            font=("Helvetica", 20, "bold")
        ).pack(pady=20)

        ttk.Button(
            self,
            text="Run Stack Example",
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

        # Capture print() output so we can show it in the Text widget
        old_stdout = sys.stdout
        buffer = sys.stdout = io.StringIO()

        try:
            s = Stack()

            print("Push some values:")
            for v in [10, 20, 30, 40, 50]:
                s.push(v)
                print(f"  push({v})")

            print("\nDisplay after pushes (top → bottom):")
            s.display()

            print("\nPeek at top:")
            try:
                print(f"  peek() -> {s.peek()}")
            except Exception as e:
                print(f"  peek() -> error: {e}")

            print("\nSearch for present and missing values:")
            for target in [30, 99]:
                found = s.search(target)
                print(f"  search({target}) -> {found}")

            print("\nPop twice:")
            for _ in range(2):
                try:
                    val = s.pop()
                    print(f"  pop() -> {val}")
                except Exception as e:
                    print(f"  pop() -> error: {e}")

            print("\nDisplay after pops:")
            s.display()

            print("\nQuick analysis run (1000 pushes, 1 search, 1 pop):")
            push_t, found, search_t, pop_t, est_mem = s.Analyze()
            print(f"  Push time (1000 items): {push_t*1e3:.2f} ms")
            print(f"  Search result:          {found} in {search_t*1e3:.3f} ms")
            print(f"  Pop time:               {pop_t*1e6:.1f} µs")
            print(f"  Estimated memory:       ~{est_mem/1024:.2f} KiB (rough estimate)")

        finally:
            sys.stdout = old_stdout

        self.output.insert("1.0", buffer.getvalue())