import pytest

from dsa.data_structures.queue.queue import Queue


@pytest.fixture
def queue():
    queue = Queue[int]()

    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)

    return queue


def test_queue_enqueue():
    queue = Queue[int]()

    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)

    assert len(queue) == 3


def test_queue_dequeue(queue):
    assert queue.dequeue() == 10
    assert queue.dequeue() == 20
    assert len(queue) == 1


def test_queue_peek(queue):
    assert queue.peek() == 10


def test_queue_empty_and_reuse():
    queue = Queue[int]()

    assert queue.is_empty()

    with pytest.raises(IndexError):
        queue.dequeue()

    with pytest.raises(IndexError):
        queue.peek()

    queue.enqueue(10)
    assert queue.dequeue() == 10

    assert queue.is_empty()

    queue.enqueue(20)
    assert queue.peek() == 20
    assert queue.dequeue() == 20
