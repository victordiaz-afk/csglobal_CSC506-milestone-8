# pages/quick_sort.py
import time
import random
from typing import List, Tuple, Dict


class Quick_sort:
    def __init__(self):
        self.array: List[int] = []

    def big_o_notation(self) -> float:
        """Crude constant-time baseline (append+pop)."""
        start_time = time.perf_counter()
        self.array.append(0)
        self.array.pop()
        return time.perf_counter() - start_time

    # Lomuto partition scheme
    def partition(self, l: int, r: int) -> int:
        pivot = self.array[r]
        i = l
        for j in range(l, r):
            if self.array[j] <= pivot:
                self.array[i], self.array[j] = self.array[j], self.array[i]
                i += 1
        self.array[i], self.array[r] = self.array[r], self.array[i]
        return i

    def kthSmallest_find(self, k: int) -> Tuple[int, float]:
        """Return (kth_value, elapsed_time). k is 1-based."""
        n = len(self.array)
        return self.kthSmallest(0, n - 1, k)

    def kthSmallest(self, l: int, r: int, k: int) -> Tuple[int, float]:
        """Quickselect: find k-th smallest (1-based) in self.array[l:r+1]."""
        start = time.perf_counter()

        # Bounds check
        if k <= 0 or l > r or k > (r - l + 1):
            raise ValueError("k is out of bounds for the current subarray")

        idx = self.partition(l, r)

        if idx - l == k - 1:
            end = time.perf_counter()
            return self.array[idx], end - start

        if idx - l > k - 1:
            return self.kthSmallest(l, idx - 1, k)

        # Search right side with adjusted k
        return self.kthSmallest(idx + 1, r, k - (idx - l + 1))

    def analyze(self, values=None, seed: int = 42, k: int = 1) -> Dict[int, Tuple[float, float, float, int]]:
        """
        For each v in values:
          - Fill the array with v random ints
          - Measure insertion time
          - Quickselect the k-th smallest and measure time
          - Compute a baseline traversal proxy (v * O(1))
        Returns dict[v] = (baseline, insert_time, quickselect_time, kth_value)
        """
        data: Dict[int, Tuple[float, float, float, int]] = {}
        if values is None:
            values = [100, 1000, 10000]
        elif isinstance(values, int):
            values = [values]

        rng = random.Random(seed)

        for v in values:
            self.array = []

            # Measure insertion time
            start_insert = time.perf_counter()
            for _ in range(v):
                self.array.append(rng.randint(1, v))
            insert_time = time.perf_counter() - start_insert

            # Measure k-th selection time
            kth_value, select_time = self.kthSmallest_find(k)

            # Crude baseline proxy
            baseline = v * self.big_o_notation()

            data[v] = (baseline, insert_time, select_time, kth_value)

            print(f"\n--- Results for length {v} ---")
            print(f"Baseline traversal units (v * O(1)): {baseline:.6e}")
            print(f"Insert time: {insert_time:.6f}s")
            print(f"Quickselect time: {select_time:.6f}s")
            print(f"k-th value (k={k}): {kth_value}")

        return data


if __name__ == "__main__":
    test = Quick_sort()
    test.analyze(k=1)