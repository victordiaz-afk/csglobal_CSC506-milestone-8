# pages/Page_five.py
import tkinter as tk
from tkinter import ttk
import io
import sys

from pages.data_types.hash import HashTable  # adjust path if needed


class PageFive(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        ttk.Label(
            self,
            text="Hash Table (Simple Output)",
            font=("Helvetica", 20, "bold")
        ).pack(pady=20)

        ttk.Button(
            self,
            text="Run Hash Table Example",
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

        # Capture prints to display in the Text widget
        old_stdout = sys.stdout
        buffer = sys.stdout = io.StringIO()
        try:
            # Build a small table
            ht = HashTable(size=8)
            print("Created HashTable(size=8)\n")

            # Inserts
            print("Inserts:")
            pairs = [
                ("apple", 100),
                ("banana", 200),
                ("orange", 300),
                ("grape", 400),
                ("banana", 250),   # update existing key
                ("melon", 500),
            ]
            for k, v in pairs:
                ht.insert(k, v)
                print(f"  insert({k!r}, {v})")

            # Searches (existing and missing)
            print("\nSearches:")
            for key in ["banana", "apple", "pear", "grape"]:
                val, t = ht.search(key)
                print(f"  search({key!r}) -> {val!r}, {t*1e6:.1f} µs")

            # Deletes
            print("\nDeletes:")
            for key in ["orange", "pear", "banana"]:
                ok = ht.delete(key)
                print(f"  delete({key!r}) -> {ok}")

            # Search again after deletions
            print("\nSearches after deletions:")
            for key in ["orange", "banana", "apple"]:
                val, t = ht.search(key)
                print(f"  search({key!r}) -> {val!r}, {t*1e6:.1f} µs")

            # Show internal arrays
            print("\nInternal arrays:")
            print(f"  keys:   {ht.keys}")
            print(f"  values: {ht.values}")

            print("\nNote:")
            print("  This table uses open addressing with linear probing.")
            print("  Deletions clear slots to None (no tombstones), which can break probe chains.")
            print("  As a result, some keys may become unreachable after certain deletion patterns.")
        finally:
            sys.stdout = old_stdout

        self.output.insert("1.0", buffer.getvalue())