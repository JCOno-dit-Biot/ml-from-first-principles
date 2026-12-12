import pytest
from dsa.data_structures.binary_tree.binary_tree import BinaryTree, Node

@pytest.fixture
def tree():
    root = Node(1, right = Node(3), left = Node(2, right = Node(5), left=Node(4)))
    tree = BinaryTree(root)
    return tree

def test_size_height(tree):
    assert len(tree) == 5
    assert tree.height() == 3

def test_size_height_empty_tree():
    empty_tree = BinaryTree()
    assert len(empty_tree) == 0
    assert empty_tree.height() == 0

def test_traversing_tree(tree):
    assert tree.inorder() == [4, 2, 5, 1, 3]
    assert tree.preorder() == [1, 2, 4, 5, 3]
    assert tree.postorder() == [4, 5, 2, 3, 1]

def test_tree_iterator(tree):
    assert list(tree) == [4, 2, 5, 1, 3]

def test_inverting_tree(tree):
    tree._invert(tree._root)
    assert list(tree) == [3,1,5,2,4]

    # inverting twice returns the original tree
    tree._invert(tree._root)
    assert list(tree) == [4, 2, 5, 1, 3]
