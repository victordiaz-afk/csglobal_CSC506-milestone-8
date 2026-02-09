# app.py
import tkinter as tk
from tkinter import ttk
from typing import Dict, Type

# === Page Imports (explicit and clear) ===
from pages.Start_page import StartPage
from pages.Page_one import PageOne
from pages.Page_two import PageTwo
from pages.Page_three import PageThree
from pages.Page_four import PageFour
from pages.Page_five import PageFive
from pages.Page_six import PageSix
from pages.Page_seven import PageSeven
from pages.Page_eight import PageEight
from pages.Page_nine import PageNine


# === Optional: App-wide configuration ===
class AppConfig:
    TITLE = "CS 506 Portfolio — Milestone 1"
    WINDOW_MIN_SIZE = (960, 640)  # width, height
    START_PAGE_KEY = "StartPage"


# === The main App shell ===
class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()

        # Window setup
        self.title(AppConfig.TITLE)
        self.minsize(*AppConfig.WINDOW_MIN_SIZE)

        # Root container that holds all pages
        container = ttk.Frame(self)
        container.pack(fill="both", expand=True)

        # Make the container expandable
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        # Registry: str key -> Frame subclass
        self._page_classes: Dict[str, Type[tk.Frame]] = {
            "StartPage": StartPage,
            "PageOne": PageOne,        # Bubble Sort (Simple Output)
            "PageTwo": PageTwo,        # Deque (Interactive)
            "PageThree": PageThree,    # Graph (Adjacency List — Simple Output)
            "PageFour": PageFour,      # Matrix Graph (Simple Output)
            "PageFive": PageFive,      # Hash Table (Simple Output)
            "PageSix": PageSix,        # Linked List (Simple Output)
            "PageSeven": PageSeven,    # Queue (Simple Output)
            "PageEight": PageEight,    # Quickselect (Simple Output)
            "PageNine": PageNine,      # Stack (Simple Output)
        }

        # Instantiated frames: str key -> Frame instance
        self.frames: Dict[str, tk.Frame] = {}

        # Create all page frames up-front (eager initialization)
        # If you prefer lazy creation, see the alternative below.
        for key, PageClass in self._page_classes.items():
            frame = PageClass(container, controller=self)
            self.frames[key] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Start with configured start page
        self.show_frame(AppConfig.START_PAGE_KEY)

        # Optional: status bar (lightweight)
        self._build_statusbar()

        # Optional: keyboard shortcuts (example)
        # self.bind("<Escape>", lambda _: self.show_frame("StartPage"))

    # --- Navigation ---
    def show_frame(self, page_key: str) -> None:
        """
        Raise the frame identified by page_key.
        Provides a safe error message if the page key is unknown.
        """
        frame = self.frames.get(page_key)
        if frame is None:
            # Fall back to StartPage if an invalid key was used
            fallback = self.frames.get(AppConfig.START_PAGE_KEY)
            if fallback is not None:
                self._set_status(f"Unknown page '{page_key}'. Falling back to Start.")
                fallback.tkraise()
            else:
                # If even StartPage is missing, raise a hard error
                raise KeyError(f"Page '{page_key}' not found and no StartPage fallback available.")
        else:
            self._set_status(f"Showing: {page_key}")
            frame.tkraise()

    # --- Optional chrome (status bar) ---
    def _build_statusbar(self) -> None:
        self.status_var = tk.StringVar(value="Ready")
        bar = ttk.Frame(self)
        bar.pack(side="bottom", fill="x")
        ttk.Label(bar, textvariable=self.status_var, anchor="w").pack(side="left", padx=8, pady=4)

    def _set_status(self, text: str) -> None:
        if hasattr(self, "status_var"):
            self.status_var.set(text)


if __name__ == "__main__":
    app = App()
    app.mainloop()