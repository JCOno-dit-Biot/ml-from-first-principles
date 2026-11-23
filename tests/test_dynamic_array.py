from dsa.data_structures.dynamic_array import DynamicArray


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

def test_dynamic_array_get_item():
    # generate with range
    array = DynamicArray(range(10))

    assert len(array) == 10
    assert array[5] == 5