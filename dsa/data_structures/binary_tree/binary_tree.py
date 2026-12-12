from collections.abc import Iterator
from typing import Generic, TypeVar

T = TypeVar("T")


class Node(Generic[T]):
    def __init__(self, value: T, right = None, left = None):
        self._value = value
        self._right: Node[T] | None = right
        self._left: Node[T] | None = left

    def value(self):
        return self._value

    def get_right(self):
            return self._right
    
    def get_left(self):
        return self._left

    def set_value(self, value):
        self._value = value 

    def set_right(self, child):
        self._right = child

    def set_left(self, child):
        self._left = child

   


class BinaryTree(Generic[T]):

    def __init__(self, root: Node[T] | None = None):
        self._root = root
        

    def _node_size(self, node: Node[T] | None) -> int:
        if node is not None:
            return 1 + self._node_size(node.get_left()) +  self._node_size(node.get_right()) 
        else:
            return 0

    def _node_height(self, node: Node[T] | None) -> int:
            if node is not None:
                return 1 + max(self._node_height(node.get_left()),self._node_height(node.get_right()))
            else:
                return 0

    def __iter__(self) -> Iterator[T]:
        # default order for iter is inorder (personal choice)
        yield from self._inorder_node(self._root)
    
    def _preorder_node(self, node: Node[T] | None) -> Iterator[T]:
        if node is not None:
            yield node.value()
            yield from self._preorder_node(node.get_left())
            yield from self._preorder_node(node.get_right())

    def _inorder_node(self, node: Node[T] | None) -> Iterator[T]:
        if node is not None:
            yield from self._inorder_node(node.get_left())
            yield node.value()            
            yield from self._inorder_node(node.get_right())

    def _postorder_node(self, node: Node[T] | None) -> Iterator[T]:
        if node is not None:
            yield from self._postorder_node(node.get_left())           
            yield from self._postorder_node(node.get_right())
            yield node.value() 

    def _invert(self, root: Node[T]):

        if root is None:
            return  

        self._invert(root._left)
        self._invert(root._right)
        
        root._left, root._right = root._right, root._left

    def height(self) -> int:
        return self._node_height(self._root)

    def __len__(self) -> int:
        return self._node_size(self._root)

    def preorder(self) -> list[T]:
        return list(self._preorder_node(self._root))

    def inorder(self) -> list[T]:
        return list(self._inorder_node(self._root))

    def postorder(self) -> list[T]:
        return list(self._postorder_node(self._root))

def main():
    root = Node(1, right = Node(3), left = Node(2, right = Node(5), left=Node(4)))
    tree = BinaryTree(root)


    print(tree.postorder())

if __name__ == "__main__" :
    main()

