from dsa.data_structures.priority_queue.priority_queue import PriorityQueue, PriorityEntry
import pytest

@pytest.mark.parametrize("other_priority,other_sequence,result",
                         [
                             (6, 1, True),
                             (1, 2, False),
                             (5, 2, False),
                             (5, 5, True)
                         ])
def test_comparison_entry(other_priority,other_sequence,result):
    entry = PriorityEntry(
        task = "important task",
        priority = 5,
        sequence = 3
    )

    other = PriorityEntry(
        task = "another task",
        priority = other_priority,
        sequence = other_sequence
    )

    assert (entry < other) == result

def test_entry_equality():
    a = PriorityEntry("Task A", priority=2, sequence=0)
    b = PriorityEntry("Task B", priority=2, sequence=0)
    c = PriorityEntry("Task C", priority=2, sequence=1)

    assert a == b
    assert a != c
    assert c > a

def test_priority_queue():
    queue = PriorityQueue()

    queue.push("Send email", priority=2)
    queue.push("Process payment", priority=1)
    queue.push("Generate report", priority=2)

    assert queue.pop() == "Process payment"
    assert queue.pop() == "Send email"
    assert queue.pop() == "Generate report"

def test_fifo_with_equal_priorities_after_pop():
    queue = PriorityQueue()

    queue.push("A", priority=1)
    queue.push("B", priority=1)
    queue.push("C", priority=1)

    assert queue.pop() == "A"

    queue.push("D", priority=1)

    assert queue.pop() == "B"
    assert queue.pop() == "C"
    assert queue.pop() == "D"

def test_empty_queue():
    queue = PriorityQueue()

    with pytest.raises(IndexError):
        queue.pop()

    queue.push("A", priority=1)

    assert queue.pop() == "A"

    with pytest.raises(IndexError):
        queue.pop()

def test_interleaved_priorities():
    queue = PriorityQueue()

    queue.push("A", priority=3)
    queue.push("B", priority=2)

    assert queue.pop() == "B"

    queue.push("C", priority=1)
    queue.push("D", priority=3)

    assert queue.pop() == "C"
    assert queue.pop() == "A"
    assert queue.pop() == "D"