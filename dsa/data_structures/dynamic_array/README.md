# Note to self:

## Time and space complexity

### Append - Amortized O(1), worst case O(n)

Every append is O(1). However if the array reaches its capacity, the storage is doubled and every element is copied resulting in O(n). As for each resize the capacity doubles, the number of copied element follows a geometric progression.  

For ex starting with capacity of 1 and append 1000 elements, there will only be 10 doubling in size with the number of copied data the sum of 2**(resize #): 1 + 2 + 4 + \cdots + 512 = 1023

### Access - O(1)

### Space - O(n)

## Iterator and Iterable

The DynamicArray class is iterable: its elements can be transversed using a loop

The DynamicArrayIterator class implements the iterator through the __iter__() and __next__() methods.
Each call to iter(array) creates a new iterator with its own index starting at 0. This allows multiple independent iterations over the same array without interfering with each other.

The iterator raises StopIteration when all elements have been visited.


