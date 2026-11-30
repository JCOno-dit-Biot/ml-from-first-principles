import pytest
from dsa.data_structures.dynamic_array.dynamic_array import DynamicArray, DynamicArrayIterator


def test_dynamic_array_init_empty():
    array = DynamicArray()
    assert len(array) == 0
    assert array.capacity() == 1

def test_dynamic_array_append_no_resize():
    array = DynamicArray()
    array.append(10)
    assert len(array) == 1
    assert array.capacity() == 1

def test_dynamic_array_append_resize():
    array = DynamicArray()
    array.append(10)
    assert array.capacity() == 1

    array.append(20)
    assert array.capacity() == 2

def test_dynamic_array_init_with_data():
    array = DynamicArray([10,20,30])

    assert len(array) == 3
    assert array.capacity() == 4

def test_getitem_out_of_bounds():
    arr = DynamicArray([1, 2, 3])

    with pytest.raises(IndexError):
        _ = arr[3]
        
def test_dynamic_array_get_item():
    # generate with range
    array = DynamicArray(range(10))

    assert len(array) == 10
    assert array[5] == 5

def test_dynamic_array_iter():
    array = DynamicArray([10,20])

    array_iter=iter(array)
    assert next(array_iter) == 10
    assert next(array_iter) == 20

    with pytest.raises(StopIteration):
        next(array_iter)


def test_multiple_iterations():
    arr = DynamicArray([1, 2, 3])

    assert list(arr) == [1, 2, 3]
    assert list(arr) == [1, 2, 3]


def test_independent_iterators():
    arr = DynamicArray([1, 2, 3])

    it1 = iter(arr)
    it2 = iter(arr)

    assert next(it1) == 1
    assert next(it1) == 2
    assert next(it2) == 1