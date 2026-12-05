import pytest

from dsa.data_structures.linked_list.linked_list import LinkedList


def test_linked_list_append():
    linked_list = LinkedList[int]()

    linked_list.append(10)
    linked_list.append(20)

    assert len(linked_list) == 2


def test_linked_list_init_with_data():
    linked_list = LinkedList[int]([10, 20, 30])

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
    linked_list = LinkedList([10, 20, 30])

    assert list(linked_list) == [10, 20, 30]
    assert list(linked_list) == [10, 20, 30]


def test_independent_iterators():
    arr = LinkedList([1, 2, 3])

    it1 = iter(arr)
    it2 = iter(arr)

    assert next(it1) == 1
    assert next(it1) == 2
    assert next(it2) == 1


def test_pop_front():
    arr = LinkedList([1, 2, 3])
    assert arr.pop_front() == 1


def test_pop_front_empty_raises():
    empty_list = LinkedList[int]()

    with pytest.raises(IndexError):
        empty_list.pop_front()


# test internal invariant directly
def test_list_head_eq_tail_size_one():
    arr = LinkedList([10, 20])

    arr.pop_front()

    assert len(arr) == 1
    assert arr._head is arr._tail  # check Node reference not just value
    assert arr[0] == 20


def test_pop_front_last_element():
    arr = LinkedList([10])

    assert arr.pop_front() == 10

    assert len(arr) == 0
    assert arr._head is None
    assert arr._tail is None

    # Ensure the list can be reused
    arr.append(20)

    assert len(arr) == 1
    assert arr[0] == 20
    assert arr._head is arr._tail
