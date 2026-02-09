# pages/data_structures/my_deque.py
import time
import random

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class deque:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def addFront(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.length += 1

    def removeFront(self):
        if self.head is None:
            raise IndexError('deque is empty')
        data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None
        self.length -= 1
        return data

    def addRear(self, data):
        new_node = Node(data)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
        self.length += 1

    def removeRear(self):
        if self.tail is None:
            raise IndexError('deque is empty')
        data = self.tail.data
        self.tail = self.tail.prev
        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None
        self.length -= 1
        return data

    # Helpers for the UI (optional)
    def to_list(self):
        cur = self.head
        out = []
        while cur is not None:
            out.append(cur.data)
            cur = cur.next
        return out

    def __len__(self):
        return self.length
