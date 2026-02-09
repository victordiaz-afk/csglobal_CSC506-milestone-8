"""Simple open-addressing hash table with linear probing.

This module provides a minimal HashTable class used by test scripts.
Note: deletion is implemented by clearing slots to None (no tombstone),
which is a simple approach but can break probe chains for some workloads.
"""
import time 

class HashTable:
    def __init__(self, size):
        # Initialize fixed-size table arrays for keys and values.
        # 'size' is the capacity of the underlying storage.
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size

    def hash_function(self, key):
        # Compute an index from the key using Python's built-in hash
        # and wrap it to the table size.
        return hash(key) % self.size

    def insert(self, key, value):
        # Insert key/value using linear probing.
        idx = self.hash_function(key)
        start = idx

        while self.keys[idx] is not None:
            # If key already exists, update value and return.
            if self.keys[idx] == key:
                self.values[idx] = value
                return
            # Otherwise move to the next slot (linear probing).
            idx = (idx + 1) % self.size
            # If we've looped back to the start, the table is full.
            if idx == start:
                raise RuntimeError("HashTable is full")

        # Place new key/value into the empty slot.
        self.keys[idx] = key
        self.values[idx] = value

    def delete(self, key):
        # Remove the key from the table by clearing its slot.
        idx = self.hash_function(key)
        start = idx

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                self.keys[idx] = None
                self.values[idx] = None
                return True
            idx = (idx + 1) % self.size
            if idx == start:
                break
        return False

    def search(self, key):
        # Search for key and return (value, elapsed_time).
        # Timing is measured with perf_counter for micro-benchmarks.
        idx = self.hash_function(key)
        start = idx
        start_time = time.perf_counter()

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                # Found: return stored value and elapsed time.
                print('found')
                end = time.perf_counter()
                return self.values[idx], (end - start_time)
            idx = (idx + 1) % self.size
            if idx == start:
                break
        # Not found: return None and elapsed time.
        end = time.perf_counter()
        return None,  ( end - start_time) 
    
    def length(self):
        # Return the configured capacity. Note: does not count occupied slots.
        return self.size



