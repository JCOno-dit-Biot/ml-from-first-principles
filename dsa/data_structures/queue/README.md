# Note to self:

## Overview and design

Implement a Queue using linked list. This demonstrate the concept of abstract data type (ADT), where the interface is independent of the underlying implementation.

A queue follows First In, First Out (FIFO): the first element added is the first one removed.

The underlying linked list maintains both head and tail references to support O(1) insertion and removal.

## Time and space complexity

### Enqueue - O(1)

Enqueue uses the linked list's append() method to add at the back of the list. As the Linked list was updated to maintain a reference to tail, the operation is O(1)

### Dequeue - O(1)

Dequeue uses the linked list's pop_front() method to remove the head node, making the operation O(1).

When the last element is removed, the linked list must reset both its head and tail references to None.

### Peek - O(1)

Peek returns the value at the head without removing it, the operation is O(1), as it only requires accessing the head node.

### Space - O(n)

The queue uses O(n) space because each of its n elements is stored in a node of the underlying linked list.