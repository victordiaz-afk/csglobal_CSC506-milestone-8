# pages/data_types/bubble_sort.py
import time
import random

class BubbleSort:
    def __init__(self):
        self.array = []

    def big_o_unit(self):
        start_time = time.perf_counter()
        self.array.append(0)
        self.array.pop()
        return time.perf_counter() - start_time

    def sort(self):
        start = time.perf_counter()
        n = len(self.array)
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if self.array[j] > self.array[j + 1]:
                    self.array[j], self.array[j + 1] = self.array[j + 1], self.array[j]
                    swapped = True
            if not swapped:
                break
        return time.perf_counter() - start

    def analyze(self, values=None):

        if values is None:
            values = [100, 1000, 10000]
        elif isinstance(values, int):
            values = [values]

        unit = self.big_o_unit()  # an illustrative micro-unit

        for v in values:
            # Reset array and measure filling time
            self.array = []
            start_insert = time.perf_counter()
            for _ in range(v):
                self.array.append(random.randint(1, v))
            insert_time = time.perf_counter() - start_insert

            # Sort and measure
            sort_time = self.sort()

            # Illustrative complexity “units” (not a formal model)
            estimated_units = (v * v) * unit

            print(f"\n--- Results for length {v} ---")
            print(f"Estimated O(n^2) 'units' (illustrative): {estimated_units:.6e}")
            print(f"Insert time: {insert_time:.6f}s")
            print(f"Sort time:   {sort_time:.6f}s")