# pages/Page_four.py
import tkinter as tk
from tkinter import ttk
import io
import sys

from pages.data_types.graph import MatrixGraph


class PageFour(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        ttk.Label(
            self,
            text="Matrix Graph (Simple Output)",
            font=("Helvetica", 20, "bold")
        ).pack(pady=20)

        ttk.Button(
            self,
            text="Run Matrix Graph Example",
            command=self.run_graph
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
            width=80,
            height=25
        )
        self.output.pack(padx=20, pady=20)

    def run_graph(self):
        self.output.delete("1.0", "end")

        # Example graph
        edges = [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 0)
        ]

        graph = MatrixGraph(edges, vertices=4)

        old_stdout = sys.stdout
        buffer = sys.stdout = io.StringIO()

        try:
            graph.print_matrix()

            print("\nDistances from 0:")
            dist, _ = graph.distances(0)
            print(dist)

            print("\nShortest path 0 → 3:")
            print(graph.shortest_path(0, 3))

            print("\nAll-pairs shortest paths:")
            for row in graph.all_pairs_shortest_paths():
                print(row)

        finally:
            sys.stdout = old_stdout

        self.output.insert("1.0", buffer.getvalue())