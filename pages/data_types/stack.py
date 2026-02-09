

# pages/stack_ds.py
import time
import random
import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None  # previous node (toward bottom of stack)


class Stack:
    """
    Linked-list based LIFO stack with O(1) push and pop.
    """
    def __init__(self):
        self.head = None
        self.length = 0

    def push(self, data):
        """Push onto stack top (O(1))."""
        node = Node(data)
        node.prev = self.head
        self.head = node
        self.length += 1

    def pop(self):
        """Pop from stack top (O(1)); raise if empty."""
        if self.head is None:
            raise IndexError("stack is empty")
        value = self.head.data
        self.head = self.head.prev
        self.length -= 1
        return value

    def peek(self):
        """Return top value without removing; raise if empty."""
        if self.head is None:
            raise IndexError("stack is empty")
        return self.head.data

    def isEmpty(self):
        """True if empty, else False."""
        return self.head is None

    def search(self, target):
        """Return True if item exists (O(n)), else False."""
        curr = self.head
        while curr is not None:
            if curr.data == target:
                return True
            curr = curr.prev
        return False

    def display(self):
        """Print stack from top to bottom."""
        print("display")
        curr = self.head
        while curr is not None:
            print(curr.data)
            curr = curr.prev

    def Analyze(self):
        """
        Run a small benchmark:
          - Push 1000 random items
          - Search for a random target once
          - Pop once
          - Estimate memory usage based on Node object size
        Returns: (push_time, search_found, search_time, pop_time, estimated_total_bytes)
        """
        print("=== Stack Operation Analysis ===\n")

        # Theoretical Complexity (informational)
        print("Theoretical Time & Space Complexity:")
        print("• Push:   O(1) time, O(1) extra space")
        print("• Pop:    O(1) time, O(1) extra space")
        print("• Peek:   O(1) time, O(1) extra space")
        print("• Search: O(n) time, O(1) extra space")
        print("• Overall for n ops: O(n) time, O(n) space\n")

        # Reset stack
        self.__init__()

        # Push 1000 random values
        t0 = time.perf_counter()
        for _ in range(1000):
            self.push(random.randint(1, 1000))
        push_time = time.perf_counter() - t0

        # Search once
        target = random.randint(1, 1000)
        t0 = time.perf_counter()
        found = self.search(target)
        search_time = time.perf_counter() - t0

        # Pop once (if any)
        t0 = time.perf_counter()
        try:
            _ = self.pop()
            pop_time = time.perf_counter() - t0
        except IndexError:
            pop_time = time.perf_counter() - t0
            print("pop() on empty stack")

        # Memory estimate (very rough)
        single_node_size = sys.getsizeof(Node(0)) + sys.getsizeof(0) + sys.getsizeof(None)
        estimated_total = single_node_size * self.length

        return push_time, found, search_time, pop_time, estimated_total