import pytest
from dsa.data_structures.binary_search_tree.binary_search_tree import BinarySearchTree

def test_binary_tree():
    bst = BinarySearchTree[int]()

    for value in [3, 1,  6, 10, 14]:
        bst.insert(value)

    assert list(bst) == [1, 3, 6, 10, 14]
    assert bst.contains(10)
    assert not bst.contains(99)
    assert bst.min() == 1
    assert bst.max() == 14

def test_duplicate_insert():
    bst = BinarySearchTree[int]()

    bst.insert(10)
    bst.insert(10)

    assert len(bst) == 1
    assert list(bst) == [10]


def test_min_max():
    bst = BinarySearchTree[int]()

    for value in [8, 3, 12, 1, 6, 10, 14]:
        bst.insert(value)

    assert bst.min() == 1
    assert bst.max() == 14


def test_empty_tree():
    bst = BinarySearchTree[int]()

    assert len(bst) == 0
    assert not bst.contains(10)
    assert list(bst) == []

    with pytest.raises(ValueError):
        bst.min()

    with pytest.raises(ValueError):
        bst.max()


def test_delete_node_with_left_child():
    bst = BinarySearchTree[int]()

    for value in [8, 3]:
        bst.insert(value)

    bst.delete(8)

    assert list(bst) == [3]
    assert len(bst) == 1


def test_delete_node_with_two_children():
    bst = BinarySearchTree[int]()

    for value in [8, 3, 12, 10, 14]:
        bst.insert(value)

    bst.delete(8)

    assert list(bst) == [3, 10, 12, 14]
    assert len(bst) == 4

def test_delete_two_children():
    # This checks something subtle: when removing the successor (10), you must preserve its child (11).
    bst = BinarySearchTree[int]()

    for value in [8, 3, 12, 10, 11, 14]:
        bst.insert(value)

    bst.delete(8)

    assert list(bst) == [3, 10, 11, 12, 14]
    assert len(bst) == 5

def test_multiple_deletions():
    bst = BinarySearchTree[int]()

    for value in [8, 3, 12, 1, 6, 10, 14, 11]:
        bst.insert(value)

    for value in [8, 12, 1, 6]:
        bst.delete(value)

    assert list(bst) == [3, 10, 11, 14]
    assert len(bst) == 4
    assert not bst.contains(8)

    with pytest.raises(KeyError):
        bst.delete(99)

    assert len(bst) == 4