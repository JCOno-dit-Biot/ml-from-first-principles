# Note to self:

## Overview and design

Implement a Priority Queue using MinHeap. This is another example of abstract data type (ADT), where the interface is independent of the underlying implementation.

A priority queue returns element with highest priority (here smallest number) first. For two tasks with same priority use First In, First Out (FIFO): the first element added is the first one removed.

Elements of the queue are PriorityEntry that maintain 3 fields, tasks, priority and sequence. Sequence is a monotonic counter that tracks insertion order. The insertion tracking cannot relie on the queue length as it would decrease on pop() before increasing again which could break FIFO for equal priority. I implemented comparison methods `__lt__` and `__gt__` based on (priority, sequence) to enable the comparisons performed in the Heap.

## Time and space complexity

### Push - O(log n) amortized

Uses the heap push method to add the entry to the list

### Pop- O(log n)

Uses the Heap pop method, returns the task only 

The priority queue requires O(n) storage for n entries. The wrapper itself adds O(1) auxiliary space per operation, excluding heap resizing.