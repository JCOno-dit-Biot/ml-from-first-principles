from collections.abc import Iterator
from typing import Generic, TypeVar

from dsa.data_structures.binary_tree.binary_tree import Node

T = TypeVar("T")


class BinarySearchTree(Generic[T]):

    def __init__(self):
        self._root: Node[T] | None = None
        self._size = 0

    ### Private methods for recursion
    def _inorder_node(self, node: Node[T] | None) -> Iterator[T]:
        if node is not None:
            yield from self._inorder_node(node.get_left())
            yield node.value()            
            yield from self._inorder_node(node.get_right())

    def _insert_node(self, node: Node[T] | None, value) -> Node[T]:
        if node is None:
            self._size += 1
            return Node(value)
        
        if value == node.value():
            return node
        if value < node.value():
            node._left = self._insert_node(node.get_left(), value)  
        else: 
            node._right = self._insert_node(node.get_right(), value)
        
        return node

    def _find_node(self, node: Node[T] | None, value) -> Node[T] | None:
        if node is None:
            return node

        if value == node.value():
            return node

        if value < node.value():
            node = self._find_node(node.get_left(), value)  
        else: 
            node = self._find_node(node.get_right(), value)

        return node

    def _min(self, node: Node[T] | None) -> Node[T]:
        if node.get_left() is None:
            return node
        else:
            node = self._min(node.get_left())
            return node

    def _max(self, node: Node[T] | None) -> Node[T]:
        if node.get_right() is None:
            return node
        else:
            node = self._max(node.get_right())
            return node

    def _delete(self, node: Node[T] | None, value):

        if node is None:
            raise KeyError(f"Value {value} does not exist in this tree")

        if node.value() == value:
            
            if node.get_right() is None and node.get_left() is None:
                self._size -= 1
                return None

            if node.get_right() is not None:
                if node.get_left() is None:
                    self._size -= 1
                    node = node.get_right()
                else:
                # case with 2 children
                    min_node_value = self._min(node.get_right()).value()
                    node.set_right(self._delete(node.get_right(), min_node_value))
                    node.set_value(min_node_value)
            else:
                self._size -= 1
                node = node.get_left()
            return node

        if value < node.value():
            node._left = self._delete(node.get_left(), value)  
        else: 
            node._right = self._delete(node.get_right(), value)

        return node


    ### Public methods
    def insert(self, value):
        self._root = self._insert_node(self._root, value)

    def contains(self, value):
        node = self._find_node(self._root,value)
        return node is not None

    def min(self):
        if self._root is None:
            raise ValueError("min is not defined for empty tree")
        min_node = self._min(self._root)
        return min_node.value()

    def max(self):
        if self._root is None:
            raise ValueError("max is not defined for empty tree")
        max_node = self._max(self._root)
        return max_node.value()

    def delete(self, value):
        self._root = self._delete(self._root, value)

    def __iter__(self):
        yield from self._inorder_node(self._root)

    def __len__(self):
        return self._size

def main():
    bst = BinarySearchTree[int]()

    for value in [8, 3, 1, 6, 10, 12, 14]:
        bst.insert(value)

    print(list(bst))


    bst.delete(10)
    print(list(bst))
    print(len(bst))
    bst.delete(8)
    print(list(bst))



if __name__ == "__main__":
    main()