from collections.abc import Iterable
from typing import Generic, TypeVar

T = TypeVar("T")

class DynamicArray(Generic[T]):
    """
    Simplified implementation of dynamic array to illustrate
    - automatic resizing
    - constant time access O(1) lookup
    """

    def __init__(self, data: Iterable[T] | None = None, capacity: int = 1):

        if capacity < 1:
            raise ValueError("Capacity must be >=1")

        self._capacity = capacity
        self._size = 0
        self._data: list[T | None] = [None] * capacity

        if data is not None:
            for value in data:
                self.append(value)

    def __len__(self) -> int:
        return self._size

    def __getitem__(self, index: int):
        if index < 0 or index > self._size:
            raise ImportError("Index is out of bounds")
        return self._data[index]

    def append(self, value):
        """
        Amortized time complexity O(1)
        Worst case O(n) due to resizing
        """
        if self._size == self._capacity:
            # double the capacity if size if too small to accept new item
            self._resize(self._capacity * 2)

        self._data[self._size] = value
        self._size += 1

    def _resize(self, new_capacity: int):
        """
        Worst case is O(n) butonly happens ainfrequently
        leads to amortized O(1) append
        """

        new_data = [None] * new_capacity

        for i in range(self._size):
            # copy over existing data
            new_data[i] = self._data[i]

        self._data = new_data
        self._capacity = new_capacity

    def capacity(self):
        return self._capacity
