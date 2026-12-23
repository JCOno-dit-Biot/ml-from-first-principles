
from typing import Generic, TypeVar
from dsa.data_structures.dynamic_array.dynamic_array import DynamicArray
T = TypeVar("T")


class MinHeap(Generic[T]):
    def __init__(self) :
        self._array = DynamicArray[T]()

    def _sift_up(self, value, idx):
        while idx > 0:
            parent_idx = (idx - 1) // 2
            if value < self._array[parent_idx]:
                self._array[idx] = self._array[parent_idx]
                self._array[parent_idx] = value
                idx = parent_idx
            else:
                return
        

    def _sift_down(self, idx):

        val = self._array[idx]

        while True:
            left = 2 * idx + 1
            right = 2 * idx + 2

            smallest_idx = None
            if right < len(self._array):
                # the current item has 2 children
                # find smallest value
                if self._array[left] < self._array[right]:
                    smallest_idx = left
                else: 
                    smallest_idx = right
                    
            elif left < len(self._array):
                smallest_idx = left

            if smallest_idx is not None:
                if val > self._array[smallest_idx]:
                    # swap with smallest child
                    self._array[idx] = self._array[smallest_idx]
                    self._array[smallest_idx] = val
                    idx = smallest_idx
                else: 
                    return
            else:
                return

    def __len__(self) -> int:
        return len(self._array)

    def is_empty(self) -> bool:
        return len(self._array) == 0

    def peek(self) -> T:
        return self._array[0]

    def push(self, value):
        if self.is_empty():
            self._array.append(value)
        else:
            self._array.append(value)
            idx = len(self._array) - 1
            self._sift_up(value, idx)
            

    def pop(self) ->T:
        if self.is_empty():
            raise IndexError("Heap is empty")
        if len(self._array) == 1:
            return self._array.pop_last()
        else:
            # replace first item with last 
            # to ensure the Tree remains full except for bottom level
            val = self._array[0]
            self._array[0] = self._array.pop_last()
            idx = 0
            # restore heap invariant    
            self._sift_down(idx)
            return val
                    
def main():
    heap = MinHeap[int]()

    for value in [7, 3, 9, 1, 5, 6]:
        heap.push(value)

    print(list(heap._array))

    print(f'first pop: {heap.pop()}')
    print(list(heap._array))

    print(f'second pop: {heap.pop()}')
    print(list(heap._array))
    
if __name__ == "__main__":
    main()