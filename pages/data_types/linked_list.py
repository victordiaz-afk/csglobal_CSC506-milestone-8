# pages/linked_list.py
import random
import time
import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.length = 0  # Track number of nodes

    def insert(self, data):
        """Append to tail (O(n))."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.length = 1
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node
        self.length += 1

    def delete(self):
        """Delete head node (O(1)); raise if empty."""
        print("delete")
        if self.head is not None:
            self.head = self.head.next
            self.length -= 1
        else:
            raise IndexError("linked list is empty")

    def search(self, target):
        """Return True if found (O(n)), else False."""
        curr = self.head
        while curr is not None:
            if curr.data == target:
                return True
            curr = curr.next
        return False

    def display(self):
        """Print elements from head to tail."""
        print("display")
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next

    def Analyze(self):
        """
        Run a small benchmark:
          - Insert 1000 random items
          - Search for a random target once
          - Delete one element (head)
          - Estimate memory usage based on Node object and fields
        Returns: (insert_time, search_found, search_time, delete_time, estimated_total_bytes)
        """
        print("=== Linked List Operation Analysis ===\n")

        # Theoretical Complexity (informational)
        print("Theoretical Time & Space Complexity:")
        print("• Insert at tail (this implementation): O(n) time, O(1) extra space")
        print("• Delete head:                         O(1) time, O(1) extra space")
        print("• Search:                               O(n) time, O(1) extra space")
        print("• Overall for n operations:             O(n^2) if always appending at tail\n")

        # Reset list
        self.__init__()

        # Insert 1000 random values
        start_time = time.perf_counter()
        for _ in range(1000):
            self.insert(random.randint(1, 1000))
        add_time_ = time.perf_counter() - start_time

        # Search once for random target
        target = random.randint(1, 1000)
        start_time = time.perf_counter()
        answer = self.search(target)
        search_time_ = time.perf_counter() - start_time

        # Delete head once
        start_time = time.perf_counter()
        self.delete()
        del_time_ = time.perf_counter() - start_time

        # Estimate memory usage (very rough)
        # Node object + its 'data' (int) + 'next' (None reference)
        single_node_size = sys.getsizeof(Node(0)) + sys.getsizeof(0) + sys.getsizeof(None)
        estimated_total = single_node_size * self.length

        return add_time_, answer, search_time_, del_time_, estimated_total