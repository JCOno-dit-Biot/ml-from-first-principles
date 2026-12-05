# Note to self:

## Overview and design

Implement a Hash Table using Python's built-in hash function. 

EThe table uses an array of buckets, each containing a list of key-value tuples. Python dictionaries are not used internally.

Tuples are immutable, so updating an existing key requires replacing its tuple.

Collisions are handled through separate chaining, where multiple key-value pairs can be stored in the same bucket.

The table supports put(), get(), delete(), contains(), and __len__().

The table automatically doubles its capacity when inserting a new element would cause the load factor (number of elements / number of buckets) to exceed 0.75.


## Time and space complexity

### put - O(1) expected, amortized

The expected time complexity is O(1), assuming a good hash distribution and a controlled load factor. In the worst case, collisions require traversing O(n) elements in a bucket.

### resizing - O(n + m) expected


When the load factor threshold is exceeded, the table doubles its capacity. 

With n stored elements and m buckets, resizing takes O(n + m) expected time, including allocating the new bucket array.

Capacity doubling results in O(log n) resizes over n insertions. The total expected rehashing work follows a geometric progression, resulting in O(n) total work and O(1) amortized resizing overhead per insertion.

### detete - O(1) expected

Locate and remove the matching key-value pair from its bucket.

The size is decremented only when the key exists. Otherwise, a KeyError is raised.

### get - O(1) expected

Calculate the bucket index using the hash function and search for the matching key.

In the worst case, all elements may collide in the same bucket, resulting in O(n) lookup time.

### constains - O(1)
 
Reuse get() and catch KeyError to distinguish missing keys from existing keys, including those storing None.

## Design consideration
Automatic shrinking is not implemented.

Shrinking would reduce unused memory after deletions but would require rehashing. Different growing and shrinking thresholds (e.g., 0.75 and 0.25) could prevent repeated resizing while preserving expected amortized O(1) insertion and deletion.s