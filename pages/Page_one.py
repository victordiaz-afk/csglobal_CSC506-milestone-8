# pages/Page_one.py
import tkinter as tk
from tkinter import ttk
import io
import sys

from pages.data_types.buble_sort import BubbleSort  # adjust path if needed


class PageOne(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.sorter = BubbleSort()

        # Layout
        style = ttk.Style()
        style.configure("Custom.TButton", font=("Helvetica", 12, "bold"), padding=14)

        self.grid_columnconfigure(0, weight=0, minsize=300)
        self.grid_columnconfigure(1, weight=7)
        for r in range(0, 7):
            self.grid_rowconfigure(r, weight=(0 if r < 1 else 1))

        ttk.Label(
            self,
            text="Bubble Sort Analysis",
            font=("Helvetica", 20, "bold"),
            foreground="#2c3e50"
        ).grid(row=0, column=0, columnspan=2, pady=(20, 10), padx=20, sticky="n")

        # Input for sizes
        ttk.Label(self, text="Array Sizes (comma-separated):", font=("Helvetica", 12, "bold")).grid(
            row=1, column=0, padx=30, pady=(30, 5), sticky="w")
        self.sizes_var = tk.StringVar(value="100, 1000, 10000")
        ttk.Entry(self, textvariable=self.sizes_var, font=("Helvetica", 12), width=30).grid(
            row=2, column=0, padx=30, pady=(0, 20), sticky="ew")

        ttk.Button(
            self,
            text="Run Analysis",
            style="Custom.TButton",
            command=self.start_analysis
        ).grid(row=3, column=0, padx=30, pady=20, sticky="ew")

        ttk.Button(
            self,
            text="← Back to Start",
            style="Custom.TButton",
            command=lambda: controller.show_frame("StartPage")
        ).grid(row=4, column=0, padx=30, pady=(20, 40), sticky="ew")

        # Results area (scrollable text)
        graph_frame = ttk.LabelFrame(
            self,
            text=" Bubble Sort Timing Results ",
            padding=14
        )
        graph_frame.grid(row=1, column=1, rowspan=6, sticky="nsew", padx=(10, 20), pady=(20, 20))
        graph_frame.grid_columnconfigure(0, weight=1)
        graph_frame.grid_rowconfigure(0, weight=1)

        canvas_frame = tk.Frame(graph_frame)
        canvas_frame.grid(row=0, column=0, sticky="nsew")

        self.graph_canvas = tk.Canvas(canvas_frame, bg="#f8f9fa", highlightthickness=1, highlightbackground="#bdc3c7")
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=self.graph_canvas.yview)
        self.graph_canvas.configure(yscrollcommand=scrollbar.set)

        self.graph_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.graph_inner = tk.Frame(self.graph_canvas, bg="#f8f9fa")
        self.inner_window = self.graph_canvas.create_window((0, 0), window=self.graph_inner, anchor="nw")

        # Correct angle brackets here
        self.graph_inner.bind("<Configure>", lambda e: self.graph_canvas.configure(scrollregion=self.graph_canvas.bbox("all")))
        self.graph_canvas.bind("<Configure>", lambda e: self.graph_canvas.itemconfigure(self.inner_window, width=e.width))

        self._build_initial_message()

    def _build_initial_message(self):
        for w in self.graph_inner.winfo_children():
            w.destroy()
        tk.Label(
            self.graph_inner,
            text=(
                "Bubble Sort is O(n²) in average/worst cases.\n"
                "Enter sizes, run the analysis, and the printed timing results\n"
                "will appear below in this app."
            ),
            font=("Helvetica", 14),
            fg="#7f8c8d",
            bg="#f8f9fa",
            justify="center"
        ).pack(pady=100)

    def start_analysis(self):
        for w in self.graph_inner.winfo_children():
            w.destroy()

        # Loading label
        loading = tk.Label(
            self.graph_inner,
            text="Running analysis...\n(This may take a moment for large arrays)",
            font=("Helvetica", 16, "bold"),
            fg="#3498db",
            bg="#f8f9fa"
        )
        loading.pack(pady=100)
        self.update_idletasks()

        # Parse sizes
        sizes_input = self.sizes_var.get().strip().replace(" ", "")
        values = None
        if sizes_input and all(part.isdigit() for part in sizes_input.split(",")):
            values = [int(x) for x in sizes_input.split(",") if int(x) > 0]
        if not values:
            values = [100, 1000, 10000]

        # Capture printed output from BubbleSort.analyze()
        old_stdout = sys.stdout
        redirected = sys.stdout = io.StringIO()
        try:
            self.sorter.analyze(values)
            output_text = redirected.getvalue()
        finally:
            sys.stdout = old_stdout

        # Display results
        for w in self.graph_inner.winfo_children():
            w.destroy()

        if "Results for length" not in output_text:
            tk.Label(self.graph_inner, text="No results generated.", fg="red", font=("Helvetica", 16), bg="#f8f9fa").pack(pady=100)
            return

        tk.Label(
            self.graph_inner,
            text="Bubble Sort Analysis Results",
            font=("Helvetica", 22, "bold"),
            fg="#2c3e50",
            bg="#f8f9fa"
        ).pack(pady=(20, 10))

        text_widget = tk.Text(
            self.graph_inner,
            font=("Consolas", 12),
            bg="#2c3e50",
            fg="#ecf0f1",
            padx=20,
            pady=20,
            wrap="none",
            height=20
        )
        text_widget.pack(pady=10, padx=30, fill="both", expand=True)
        text_widget.insert("1.0", output_text)
        text_widget.config(state="disabled")

        tk.Label(
            self.graph_inner,
            text="Note: Arrays are random; times vary. The O(n²) 'units' are illustrative.",
            font=("Helvetica", 11),
            fg="#7f8c8d",
            bg="#f8f9fa"
        ).pack(pady=20)