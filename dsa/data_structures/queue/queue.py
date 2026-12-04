from dsa.data_structures.linked_list.linked_list import LinkedList

class Queue[T]:

    def __init__(self):
        self._data = LinkedList[T]()

    def is_empty(self):
        return len(self._data) == 0
    
    def enqueue(self, value: T) -> None:
        self._data.append(value) # O(1) is list maintain a reference to tail

    def dequeue(self) -> T:
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._data.pop_front()
        
    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._data[0]

    def __len__(self) -> int:
        return len(self._data)