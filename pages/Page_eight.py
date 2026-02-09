# pages/Page_eight.py
import tkinter as tk
from tkinter import ttk
import io
import sys

from pages.data_types.quick_sort import Quick_sort


class PageEight(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        ttk.Label(
            self,
            text="Quickselect (Simple Output)",
            font=("Helvetica", 20, "bold")
        ).pack(pady=20)

        ttk.Button(
            self,
            text="Run Quickselect Example",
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

        sorter = Quick_sort()

        # Capture stdout
        old_stdout = sys.stdout
        buffer = sys.stdout = io.StringIO()
        try:
            print("Quickselect analysis (k=1) on sizes: [100, 1000, 5000]\n")
            sorter.analyze(values=[100, 1000, 5000], k=1)
        except Exception as e:
            print(f"Error during analysis: {e}")
        finally:
            sys.stdout = old_stdout

        self.output.insert("1.0", buffer.getvalue())