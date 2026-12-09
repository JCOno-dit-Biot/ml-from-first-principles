# Note to self:

## Overview and design

A Binary Tree consists of Nodes with at most 2 children (left and right). Each `Node` has a value and maintains a reference to its children. The Tree only references the root `Node`. There is no ordering constraint and nodes can be connected to one another directly without going through the `BinaryTree` interface. As Nodes can be connected without going through the Tree interface, the size of the tree (# of Nodes) cannot be reliably maintained using a simple counter without controlling structural modifications.

## Time complexity

### Size O(n)
Each node must be visited to calculate the sum. The recursive relationship is 1 + size(left) + size(right)

### Height O(n)
Each node must be visited to calculate the height. The recursive relationship is 1 + max(height(left), height(right))

### Traversal O(n)
Preorder: Root → Left → Right.
Inorder: Left → Root → Right.
Postorder: Left → Right → Root.

Each node is visited exactly once. Leveraged generators with yield from to avoid creating extra lists in memory at each recursion step

## Auxiliary Space complexity
Auxiliary space is the additional memory required by the algorithm, excluding its input. Recursive calls require memory in the python call stack. The max recursion depth depends on the height h so auxiliary space is O(h).
For a perfect binary tree the number of node n follows a geometric progression: n = 1 + 2 + 4 + ... + 2<sup>h-1</sup>, so solving for h: h = log(n + 1). Space complexity is O(log n).
For an unbalanced tree (each node has one child): h =n so space complexity is O(n).
The public traversal methods return a list in this implementation so they allocate O(n) memory to the result.

## Iterator and Iterable
Private traversal methods are generators, `yield` produces a single value while `yield from` delegates to another iterable
In this implementation, `__iter__` default to inorder traversal

## Design choices
The use of private method to implement the recursion avoids unnecessarily creating sub `BinaryTree` objects.
A general `BinaryTree` has no predefined insertion order