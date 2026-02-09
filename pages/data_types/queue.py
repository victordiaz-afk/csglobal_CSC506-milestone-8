# pages/queue_ds.py
import time
import random
import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class queue:
    """
    Linked-list based FIFO queue with O(1) enqueue and dequeue.
    NOTE: This class name matches your original ('queue') for compatibility.
    """
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def enqueue(self, data):
        """Add to tail in O(1)."""
        node = Node(data)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.length += 1

    def dequeue(self):
        """Remove from head in O(1); raise if empty."""
        print("delete")
        if self.head is None:
            raise IndexError("queue is empty")
        self.head = self.head.next
        self.length -= 1
        if self.head is None:
            self.tail = None  # queue became empty

    def front(self):
        """Peek at head; raise if empty."""
        if self.head is None:
            raise IndexError("queue is empty")
        return self.head.data

    def isEmpty(self):
        """Return True if empty, else False (fixed logic)."""
        return self.head is None

    def search(self, target):
        """Return True if target exists (O(n)), else False."""
        curr = self.head
        while curr is not None:
            if curr.data == target:
                return True
            curr = curr.next
        return False

    def display(self):
        """Print elements from head to tail."""
        print("display")
        curr = self.head
        while curr is not None:
            print(curr.data)
            curr = curr.next

    def Analyze(self):
        """
        Run a small benchmark:
          - Enqueue 1000 random items
          - Search for a random target once
          - Dequeue once
          - Estimate memory usage based on Node object size
        Returns: (enqueue_time, search_found, search_time, dequeue_time, estimated_total_bytes)
        """
        print("=== Queue Operation Analysis ===\n")

        # Theoretical Complexity (informational)
        print("Theoretical Time & Space Complexity:")
        print("• Enqueue (tail):  O(1) time, O(1) extra space")
        print("• Dequeue (head):  O(1) time, O(1) extra space")
        print("• Search:          O(n) time, O(1) extra space")
        print("• Overall (n ops): O(n) time, O(n) space\n")

        # Reset
        self.__init__()

        # Enqueue 1000 random values
        t0 = time.perf_counter()
        for _ in range(1000):
            self.enqueue(random.randint(1, 1000))
        enqueue_time = time.perf_counter() - t0

        # Search once
        target = random.randint(1, 1000)
        t0 = time.perf_counter()
        found = self.search(target)
        search_time = time.perf_counter() - t0

        # Dequeue once
        t0 = time.perf_counter()
        try:
            self.dequeue()
            dequeue_time = time.perf_counter() - t0
        except IndexError:
            dequeue_time = time.perf_counter() - t0  # still record
            print("dequeue() on empty queue")

        # Memory estimate (very rough)
        single_node_size = sys.getsizeof(Node(0)) + sys.getsizeof(0) + sys.getsizeof(None)
        estimated_total = single_node_size * self.length

        return enqueue_time, found, search_time, dequeue_time, estimated_total