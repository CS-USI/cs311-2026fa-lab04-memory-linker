# Lab 4: The Memory Linker - starter.
#
# Complete DoublyLinkedList below. See the assignment,
# Part B, for the full requirements. No node may ever become
# unreachable from `head` after any sequence of operations.


class _Node:
    __slots__ = ("value", "prev", "next")

    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def insert_front(self, value):
        # TODO
        raise NotImplementedError

    def insert_back(self, value):
        # TODO
        raise NotImplementedError

    def delete(self, value):
        # Remove the first node matching `value`. Return True if removed, False if not found.
        # TODO
        raise NotImplementedError

    def reverse(self):
        # Reverse the list in place.
        # TODO
        raise NotImplementedError

    def insert(self, index, value):
        # Insert `value` so it becomes the element at `index` (0 through
        # len(self), inclusive). Traverse from whichever end is closer to
        # `index` to minimize steps.
        # TODO
        raise NotImplementedError

    def delete_at(self, index):
        # Remove and return the value at `index`. Raise IndexError if out of range.
        # TODO
        raise NotImplementedError

    def __iter__(self):
        # TODO: front-to-back traversal.
        raise NotImplementedError
