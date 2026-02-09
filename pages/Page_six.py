# pages/Page_six.py
import tkinter as tk
from tkinter import ttk
import io
import sys

from pages.data_types.linked_list import LinkedList


class PageSix(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        ttk.Label(
            self,
            text="Linked List (Simple Output)",
            font=("Helvetica", 20, "bold")
        ).pack(pady=20)

        ttk.Button(
            self,
            text="Run Linked List Example",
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

        # Capture print() output
        old_stdout = sys.stdout
        buffer = sys.stdout = io.StringIO()

        try:
            ll = LinkedList()

            print("Create list and insert values:")
            for v in [10, 20, 30, 40, 50]:
                ll.insert(v)
                print(f"  insert({v})")

            print("\nDisplay after inserts:")
            ll.display()

            print("\nSearch for present and missing values:")
            for target in [30, 99]:
                found = ll.search(target)
                print(f"  search({target}) -> {found}")

            print("\nDelete head once:")
            try:
                ll.delete()
                print("  delete() -> success")
            except Exception as e:
                print(f"  delete() -> error: {e}")

            print("\nDisplay after delete:")
            ll.display()

            print("\nQuick analysis run (1000 inserts, 1 search, 1 delete):")
            add_time, found, search_time, del_time, est_mem = ll.Analyze()
            print(f"  Insert time (1000 items): {add_time*1e3:.2f} ms")
            print(f"  Search result:            {found} in {search_time*1e3:.3f} ms")
            print(f"  Delete time:              {del_time*1e6:.1f} µs")
            print(f"  Estimated memory:         ~{est_mem/1024:.2f} KiB (rough estimate)")

        finally:
            sys.stdout = old_stdout

        self.output.insert("1.0", buffer.getvalue())