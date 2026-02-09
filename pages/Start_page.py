# pages/Start_page.py
import tkinter as tk
from tkinter import ttk

class StartPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        # Title
        ttk.Label(
            self,
            text="CS 506 Portfolio – Milestone 1",
            font=("Helvetica", 18, "bold")
        ).pack(pady=20)

        ttk.Label(
            self,
            text="Select a Data Structure / Algorithm",
            font=("Helvetica", 12)
        ).pack(pady=10)

        # === BUTTON CONTAINER ===
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=20)

        # Make columns expand evenly
        for col in range(3):
            button_frame.grid_columnconfigure(col, weight=1, pad=10)

        # Button style
        style = ttk.Style()
        style.configure("Menu.TButton", font=("Helvetica", 11), padding=12)

        # === BUTTONS (row, column) ===
        buttons = [
            ("Bubble Sort",  "PageOne"),
            ("Deque",        "PageTwo"),
            ("Graph List",   "PageThree"),
            ("Matrix Graph", "PageFour"),
            ("Hash Table",   "PageFive"),
            ("Linked List",  "PageSix"),
            ("Queue",        "PageSeven"),
            ("Quickselect",  "PageEight"),
            ("Stack",        "PageNine"),
        ]

        # Place buttons in a grid (3 per row)
        for i, (text, page) in enumerate(buttons):
            r, c = divmod(i, 3)
            ttk.Button(
                button_frame,
                text=text,
                style="Menu.TButton",
                command=lambda p=page: controller.show_frame(p)
            ).grid(row=r, column=c, padx=10, pady=10, sticky="ew")
