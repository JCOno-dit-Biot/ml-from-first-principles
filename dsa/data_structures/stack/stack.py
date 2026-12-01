from dsa.data_structures.linked_list.linked_list import LinkedList

class Stack[T]:

    def __init__(self):
        self._data = LinkedList[T]()

    def is_empty(self):
        return len(self._data) == 0
    
    def push(self, value):
        self._data.prepend(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._data.pop_front()
        
    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._data[0]

    def __len__(self):
        return len(self._data)