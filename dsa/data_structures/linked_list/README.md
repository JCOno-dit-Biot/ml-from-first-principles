# Note to self:

## Overview and design

Implement linked lists without using python list. The list can be created with or without data. Keep track of head node and the list size, no tail. 

## Time and space complexity

### Append - O(n)

Every append is O(n) as one need to traverse the entire list to add a new item. If the linked list were keeping track of the tail append would become 0(1). Prepend are 0(1) for that reason.

### Initialization O(n)

Initializing with n elements using repeated calls to append() would require O($x^2$) operations.

Instead, a temporary reference to the last inserted node is maintained during initialization. This avoids repeated traversals and reduces construction time to O(n), without requiring a permanent tail reference

### Access - O(n)

Same reasoning, need to traverse list until one reaches the item

### Length - O(1)

### Space - O(n)

## Iterator and Iterable

The LinkedList class is iterable using the LinkedListIterator class which implements the iterator through the __iter__() and __next__() methods. 

Each iterator maintains a reference to the current node rather than an index. Retrieving the next element therefore takes O(1), making a complete traversal O(n).

Using indexed access for each element would instead result in O(n²), since each lookup requires traversing the linked list.

The iterator raises StopIteration when all elements have been visited.


