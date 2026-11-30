from dsa.data_structures.linked_list.linked_list import LinkedList
import pytest

def test_linked_list_append():
    linked_list = LinkedList[int]()

    linked_list.append(10)
    linked_list.append(20)

    assert len(linked_list) == 2

def test_linked_list_init_with_data():
    linked_list = LinkedList[int]([10,20,30])

    assert len(linked_list) == 3
    assert linked_list[0] == 10
    assert linked_list[1] == 20
    assert linked_list[2] == 30

def test_linked_list_prepend():
    linked_list = LinkedList[int]()

    linked_list.append(10)
    linked_list.append(20)
    linked_list.prepend(5)

    assert len(linked_list) == 3
    assert linked_list[0] == 5
    assert linked_list[1] == 10
    assert linked_list[2] == 20

    with pytest.raises(IndexError):
        linked_list[5]

def test_linked_list_invalid_index():
    linked = LinkedList[int]()

    with pytest.raises(IndexError):
        linked[0]

    linked.append(10)

    with pytest.raises(IndexError):
        linked[-1]

def test_linked_list_iter():
    linked_list = LinkedList([10,20,30])

    assert list(linked_list) == [10, 20, 30]
    assert list(linked_list) == [10, 20, 30]

def test_independent_iterators():
    arr = LinkedList([1, 2, 3])

    it1 = iter(arr)
    it2 = iter(arr)

    assert next(it1) == 1
    assert next(it1) == 2
    assert next(it2) == 1