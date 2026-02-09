# pages/Page_two.py
import tkinter as tk
from tkinter import ttk, messagebox
import io
import sys
import random

from pages.data_types.dequeue import deque  # adjust path if you used a different filename


class PageTwo(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.dq = deque()

        style = ttk.Style()
        style.configure("Custom.TButton", font=("Helvetica", 12, "bold"), padding=12)

        # Grid setup
        self.grid_columnconfigure(0, weight=0, minsize=320)
        self.grid_columnconfigure(1, weight=7)
        for r in range(0, 8):
            self.grid_rowconfigure(r, weight=(0 if r < 1 else 1))

        # Header
        ttk.Label(
            self,
            text="Deque (Double-Ended Queue)",
            font=("Helvetica", 20, "bold"),
            foreground="#2c3e50"
        ).grid(row=0, column=0, columnspan=2, pady=(20, 10), padx=20, sticky="n")

        # ===== Left panel: controls =====
        left = ttk.LabelFrame(self, text=" Controls ", padding=14)
        left.grid(row=1, column=0, rowspan=6, sticky="nsew", padx=(20, 10), pady=(10, 20))
        left.grid_columnconfigure(0, weight=1)

        # Input field
        ttk.Label(left, text="Value:", font=("Helvetica", 12, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 6))
        self.value_var = tk.StringVar(value="42")
        ttk.Entry(left, textvariable=self.value_var, font=("Helvetica", 12)).grid(row=1, column=0, sticky="ew", pady=(0, 10))

        # Buttons
        btns = tk.Frame(left)
        btns.grid(row=2, column=0, sticky="ew", pady=(5, 10))
        btns.grid_columnconfigure(0, weight=1)
        btns.grid_columnconfigure(1, weight=1)

        ttk.Button(btns, text="Add Front", style="Custom.TButton", command=self.add_front)\
            .grid(row=0, column=0, sticky="ew", padx=(0, 6), pady=4)
        ttk.Button(btns, text="Add Rear", style="Custom.TButton", command=self.add_rear)\
            .grid(row=0, column=1, sticky="ew", padx=(6, 0), pady=4)
        ttk.Button(btns, text="Remove Front", style="Custom.TButton", command=self.remove_front)\
            .grid(row=1, column=0, sticky="ew", padx=(0, 6), pady=4)
        ttk.Button(btns, text="Remove Rear", style="Custom.TButton", command=self.remove_rear)\
            .grid(row=1, column=1, sticky="ew", padx=(6, 0), pady=4)

        ttk.Button(left, text="Add Random (Rear)", command=self.add_random).grid(row=3, column=0, sticky="ew", pady=(6, 4))
        ttk.Button(left, text="Clear Deque", command=self.clear_deque).grid(row=4, column=0, sticky="ew", pady=(2, 8))

        # Info row
        info_frame = tk.Frame(left)
        info_frame.grid(row=5, column=0, sticky="ew", pady=(6, 0))
        ttk.Label(info_frame, text="Length:", font=("Helvetica", 11)).pack(side="left")
        self.len_label = ttk.Label(info_frame, text="0", font=("Helvetica", 11, "bold"))
        self.len_label.pack(side="left", padx=(6, 0))

        ttk.Button(left, text="← Back to Start", command=lambda: controller.show_frame("StartPage"))\
            .grid(row=6, column=0, sticky="ew", pady=(20, 0))

        # ===== Right panel: visualization & log =====
        right = ttk.LabelFrame(self, text=" Deque State & Log ", padding=14)
        right.grid(row=1, column=1, rowspan=6, sticky="nsew", padx=(10, 20), pady=(10, 20))
        right.grid_columnconfigure(0, weight=1)
        right.grid_rowconfigure(1, weight=1)

        # Deque visual (simple chips)
        self.deque_visual = tk.Canvas(right, height=80, bg="#f8f9fa", highlightthickness=1, highlightbackground="#bdc3c7")
        self.deque_visual.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        # Log text with scrollbar
        log_frame = tk.Frame(right)
        log_frame.grid(row=1, column=0, sticky="nsew")
        log_frame.grid_columnconfigure(0, weight=1)
        log_frame.grid_rowconfigure(0, weight=1)

        self.log_text = tk.Text(
            log_frame,
            font=("Consolas", 11),
            bg="#2c3e50",
            fg="#ecf0f1",
            padx=12,
            pady=12,
            wrap="word"
        )
        self.log_text.grid(row=0, column=0, sticky="nsew")
        log_scroll = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        log_scroll.grid(row=0, column=1, sticky="ns")
        self.log_text.configure(yscrollcommand=log_scroll.set)

        self._log("Deque page initialized.")
        self._refresh_visual()

    # ===== Actions =====
    def add_front(self):
        value = self._parse_value(self.value_var.get())
        self.dq.addFront(value)
        self._log(f"addFront({value})")
        self._refresh_visual()

    def add_rear(self):
        value = self._parse_value(self.value_var.get())
        self.dq.addRear(value)
        self._log(f"addRear({value})")
        self._refresh_visual()

    def remove_front(self):
        try:
            val = self.dq.removeFront()
            self._log(f"removeFront() -> {val}")
        except IndexError as e:
            messagebox.showwarning("Deque is empty", str(e))
            self._log("removeFront() -> IndexError: deque is empty")
        self._refresh_visual()

    def remove_rear(self):
        try:
            val = self.dq.removeRear()
            self._log(f"removeRear() -> {val}")
        except IndexError as e:
            messagebox.showwarning("Deque is empty", str(e))
            self._log("removeRear() -> IndexError: deque is empty")
        self._refresh_visual()

    def add_random(self):
        val = random.randint(0, 999)
        self.dq.addRear(val)
        self._log(f"addRear({val}) [random]")
        self._refresh_visual()

    def clear_deque(self):
        # Simple clear by popping until empty
        count = 0
        while len(self.dq) > 0:
            self.dq.removeRear()
            count += 1
        self._log(f"Cleared deque ({count} removed).")
        self._refresh_visual()

    # ===== Helpers =====
    def _parse_value(self, raw):
        # Try int, else fall back to string
        try:
            return int(raw)
        except ValueError:
            s = str(raw).strip()
            return s if s != "" else 0

    def _log(self, msg):
        self.log_text.insert("end", msg + "\n")
        self.log_text.see("end")

    def _refresh_visual(self):
        # Update length label
        self.len_label.config(text=str(len(self.dq)))

        # Draw deque contents as simple boxes left->right (head to tail)
        self.deque_visual.delete("all")
        items = self.dq.to_list()
        x = 12
        y = 20
        h = 40
        for idx, item in enumerate(items):
            text = str(item)
            # Chip style rectangle
            self.deque_visual.create_rectangle(x, y, x + 60, y + h, fill="#e8f4ff", outline="#5dade2")
            self.deque_visual.create_text(x + 30, y + h / 2, text=text, fill="#2c3e50", font=("Helvetica", 10, "bold"))
            x += 68  # spacing
        # Labels for ends
        self.deque_visual.create_text(10, y + h + 18, text="Head →", anchor="w", fill="#7f8c8d", font=("Helvetica", 9))
        if items:
            self.deque_visual.create_text(x - 10, y + h + 18, text="← Tail", anchor="e", fill="#7f8c8d", font=("Helvetica", 9))