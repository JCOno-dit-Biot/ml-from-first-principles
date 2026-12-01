# Note to self:

## Overview and design

Implement a stack using linked list. This demonstrate the concept of abstract data type (ADT), where the interface is independent of the underlying implementation.

A stack follows Last In, First Out (LIFO): the last element added is the first one removed.

## Time and space complexity

### Push - O(1)

Push uses the linked list's prepend() method to insert a new element at the head, making the operation O(1).

### Peek and Pop - O(1)

Peek returns the value at the head without removing it, while pop removes and returns the head's value.
Both operations are O(1), as they only require accessing or updating the head node.

