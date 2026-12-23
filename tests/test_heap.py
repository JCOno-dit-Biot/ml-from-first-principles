import pytest
from dsa.data_structures.heap.heap import MinHeap

def test_push():
    heap = MinHeap[int]()

    for value in [5, 3, 8, 1]:
        heap.push(value)

    assert heap.peek() == 1
    assert len(heap) == 4

def test_empty_heap_raises():
    heap = MinHeap[int]()
    with pytest.raises(IndexError):
        heap.pop()
        heap.peek()

def test_push_duplicates():
    heap = MinHeap[int]()

    for value in [3, 3, 1, 1]:
        heap.push(value)

    assert heap.peek() == 1
    assert len(heap) == 4

def test_pop():
    heap = MinHeap[int]()

    for value in [7, 3, 9, 1, 5]:
        heap.push(value)

    assert len(heap) == 5
    assert heap.peek() == 1

    assert heap.pop() == 1
    assert heap.pop() == 3
    assert heap.pop() == 5
    assert heap.pop() == 7
    assert heap.pop() == 9

def test_pop_single_element():
    heap = MinHeap[int]()
    heap.push(5)

    assert heap.pop() == 5
    assert len(heap) == 0
    assert heap.is_empty()

def test_interleaved_ops():

    heap = MinHeap[int]()
    
    for value in [7, 3, 9, 1, 5]:
        heap.push(value)

    assert len(heap) == 5
    assert heap.peek() == 1

    assert heap.pop() == 1
    assert len(heap) == 4

    heap.push(1)
    assert len(heap) == 5
    assert heap.pop() == 1

def assert_heap_invariant(heap):
    n = len(heap)

    for idx in range(n // 2):
        left = 2 * idx + 1
        right = 2 * idx + 2

        assert heap._array[idx] <= heap._array[left]

        if right < n:
            assert heap._array[idx] <= heap._array[right]

def test_heap_invariant():
    heap = MinHeap[int]()

    for value in [7, 3, 9, 1, 5, 5, 6]:
        heap.push(value)
        assert_heap_invariant(heap)

    while not heap.is_empty():
        heap.pop()
        assert_heap_invariant(heap)