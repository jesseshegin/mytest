"""
Day 42 - Building data structures
You will learn: linked lists, binary search trees, heaps, an LRU cache.
"""

import heapq
from collections import OrderedDict
from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class Node:
    value: Any
    next: Optional["Node"] = None


class LinkedList:
    """Each node points to the next one. Adding at the front is O(1)."""

    def __init__(self, values=()):
        self.head = None
        for value in reversed(list(values)):
            self.push(value)

    def push(self, value):
        self.head = Node(value, self.head)

    def reverse(self):                    # a classic interview question
        previous, current = None, self.head
        while current:
            current.next, previous, current = previous, current, current.next
        self.head = previous

    def __iter__(self):
        node = self.head
        while node:
            yield node.value
            node = node.next


class Tree:
    """Binary search tree: smaller values go left, larger go right."""

    def __init__(self, value):
        self.value, self.left, self.right = value, None, None

    def insert(self, value):
        if value == self.value:
            return
        side = "left" if value < self.value else "right"
        child = getattr(self, side)
        if child:
            child.insert(value)
        else:
            setattr(self, side, Tree(value))

    def __iter__(self):                   # left, me, right = sorted order
        if self.left:
            yield from self.left
        yield self.value
        if self.right:
            yield from self.right


class LRUCache:
    """Keeps recent items. When full, drops the least recently used one."""

    def __init__(self, capacity):
        self.capacity, self.data = capacity, OrderedDict()

    def get(self, key, default=None):
        if key not in self.data:
            return default
        self.data.move_to_end(key)        # mark as recently used
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False) # remove the oldest


linked = LinkedList([1, 2, 3])
linked.push(0)
linked.reverse()
print(list(linked))

tree = Tree(50)
for value in [30, 70, 20, 40, 60]:
    tree.insert(value)
print(list(tree))

cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")                            # "a" is now the most recent
cache.put("c", 3)                         # so "b" is dropped
print(list(cache.data))

# A heap always gives you the smallest item: ideal for priorities.
jobs = []
for job in [(3, "sleep"), (1, "fix bug"), (2, "write tests")]:
    heapq.heappush(jobs, job)
while jobs:
    print(heapq.heappop(jobs))

# YOUR TURN
# 1. Add find(value) and height() to Tree.
# 2. Detect whether a linked list loops back on itself.
# 3. Build a queue out of two stacks.
