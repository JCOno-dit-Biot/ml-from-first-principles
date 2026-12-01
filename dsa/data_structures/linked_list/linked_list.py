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

        if data is not None:
            for value in data:
                new_node = Node(value)
                self._size += 1
                if self._head is None :
                    self._head =  new_node
                    last_node_added = self._head
                else:
                    last_node_added.set_next(new_node)
                    last_node_added = new_node
                    
    def pop_front(self):
        head_value = self._head.node_value()
        # replace current head by Node 1
        self._head=self._head.next_node()
        self._size -= 1
        return head_value
    
    def append(self, value: T):
        new_node = Node(value)
        self._size += 1
        if self._head is None :
            self._head =  new_node
        else:
            node = self._head
            while node.next_node() is not None:
                node = node.next_node()
            node.set_next(new_node)
        
    def prepend(self, value: T):
        node = Node(value)
        node.set_next(self._head)
        self._head = node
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

