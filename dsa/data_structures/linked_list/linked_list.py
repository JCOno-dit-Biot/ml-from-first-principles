from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

T = TypeVar("T")

class Node(Generic[T]):

    def __init__(self, value: T):
        self._value = value
        self._next: Node[T] | None = None
        
    def set_next(self, value: T):
        self._next = value

    def node_value(self) -> T:
        return self._value

    def next_node(self):
        return self._next


class LinkedList(Generic[T]):

    def __init__(self, data: Iterable[T] | None = None):
        self._head: Node | None = None
        self._size = 0
        self._tail : Node | None = None

        if data is not None:
            for value in data:
                self.append(value)
                    
    def pop_front(self):

        if self._size >= 1:
            head_value = self._head.node_value()
            # replace current head by Node 1
            self._head=self._head.next_node()
            self._size -= 1
        else: 
            raise IndexError("Linked list is empty")

        # once head removed check if list is empty
        if self._head is None:
            # if it is update tail to None
            self._tail = None
            
        return head_value

    def append(self, value: T):
        new_node = Node(value)
        self._size += 1
        if self._tail is None :
            self._head =  new_node
            self._tail = new_node
        else:
            self._tail.set_next(new_node)
            self._tail = new_node
        
    def prepend(self, value: T):
        node = Node(value)
        node.set_next(self._head)
        self._head = node
        if self._head.next_node() is None:
            self._tail = self._head
        self._size += 1

    def __len__(self):
        return self._size

    def __iter__(self) -> Iterator[T]:
        return LinkedListIterator(self)
        
    def __getitem__(self, key: int) -> T:

        if key < 0 or key > self._size - 1:
            raise IndexError
        
        if key == 0 and self._size > 0:
            return self._head.node_value()
        
        k=0
        node = self._head

        while k < key:
            k+=1
            node = node.next_node()
        return node.node_value()


class LinkedListIterator(Iterator[T], Generic[T]):

    def __init__(self, linked_list: LinkedList):
        self.current_node = linked_list._head

    def __iter__(self) -> Iterator[T]:
        return self

    def __next__(self) -> T:
        
        if self.current_node is None:
            raise StopIteration
        
        current_value = self.current_node.node_value()
        self.current_node = self.current_node.next_node()
        
        return current_value

