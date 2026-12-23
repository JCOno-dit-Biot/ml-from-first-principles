from collections.abc import Iterable, Iterator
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
        if index < 0 or index >= self._size:
            raise IndexError("Index is out of bounds")
        return self._data[index]

    def __setitem__(self, index: int, value):
        if index < 0 or index >= self._size:
            raise IndexError("Index is out of bounds")
        self._data[index] = value

    def __iter__(self) -> Iterator[T]:
        return DynamicArrayIterator(self)

    def append(self, value):
        """
        Amortized time complexity O(1)
        Memory usage is O(n)
        Worst case O(n) due to resizing
        """
        if self._size == self._capacity:
            # double the capacity if size if too small to accept new item
            self._resize(self._capacity * 2)

        self._data[self._size] = value
        self._size += 1

    def pop_last(self):
        if self._size == 0:
            raise IndexError("Array is empty")
        val = self._data[self._size - 1]
        self._data[self._size - 1] = None
        # decrement size by 1
        self._size-=1
        return val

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


class DynamicArrayIterator(Iterator[T], Generic[T]):
    def __init__(self, arr: DynamicArray):
        self._pointer_idx = 0
        self._arr = arr

    def __iter__(self) -> Iterator[T]:
        return self

    def __next__(self) -> T:
        if self._pointer_idx < len(self._arr):
            current_val = self._arr[self._pointer_idx]
            # update pointer
            self._pointer_idx += 1
        else:
            raise StopIteration

        return current_val
