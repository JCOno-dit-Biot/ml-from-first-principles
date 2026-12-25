# Note to self:

## Overview and design

Heaps are a distinct type of tree with its own invariant. A binary heap is a complete binary tree: every level is fully populated except possibly the last, which must be filled from left to right. There are 2 kinds of Heaps: MinHeap and MaxHeap. In this example, we coded MinHeap where the ordering rule is that a parent must be smaller or equal to its children. The underlying structure is an array (or list). For an item at index `i`, the two children are stored at left: `2*i + 1` and right `2*i +2`. The relationship between a child and its parent is `(i - 1) // 2`.

For this structure, I have decided to reuse `DynamicArray` and add the relevant methods: `pop_last` and `__setitem__`

The alternative Heap is MaxHeap where each parent is >= to its children making the root the largest value of the Heap

## Time complexity

A Heap has an advantage over regular BT as they are complete so `h` is guaranteed to be O(log n).
Private methods `_sift_up` and `_sift_down` are iterative, they do not require recursive calls.

### Size O(1)
Rely on the `DynamicArray.__len__()` method which is O(1)

### Pop O(h)
Pop returns the first item in the list. To maintain the "almost" full tree, replace the root with the last entry in the array, then `_sift_down()` until the invariant is restored. As the Tree is balance O(h) = O(log(n)). Popping elements sequentially returns them ordered.

### Push O(h)
Add a value at the end of the list. To restore the invariant use the internal `_sift_up()` until the each parent is less or equal to child.

As Heaps use `DynamicArray` which can be resized on push and take O(n) time and temporary O(n) extra memory when resizing occurs. The amortized bound remains O(log n).

### Peek O(1)
Returns the root element without removing it. As the root is stored at index 0, the operation takes O(1) time.

## Auxiliary Space complexity

All methods are O(1) space except for push. The iterative _sift_up() and _sift_down() methods require O(1) auxiliary space. However, push() can temporarily require O(n) additional memory when the underlying DynamicArray resizes.