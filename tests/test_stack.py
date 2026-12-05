import pytest

from dsa.data_structures.stack.stack import Stack


@pytest.fixture
def stack():
    stack = Stack[int]()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    return stack


def test_stack_push():
    stack = Stack[int]()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    assert len(stack) == 3


def test_stack_pop(stack):
    assert stack.pop() == 30
    assert stack.pop() == 20
    assert len(stack) == 1


def test_stack_peek(stack):
    assert len(stack) == 3
    assert stack.peek() == 30
    assert len(stack) == 3


def test_stack_empty():
    stack = Stack[int]()

    assert stack.is_empty()

    with pytest.raises(IndexError):
        stack.pop()

    with pytest.raises(IndexError):
        stack.peek()
