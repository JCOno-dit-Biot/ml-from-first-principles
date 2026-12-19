# Note to self:

## Overview and design

A Binary Search Tree consists of Nodes with at most 2 children (left and right). Each `Node` has a value and maintains a reference to its children. The difference with regular Binary Tree is that Nodes are ordered: every value in the left subtree must be smaller than the node's value, and every value in the right subtree must be greater. This invariant holds recursively for every subtree.. This must hold tree for any sub-tree.

The `BST` has insert, delete and find method. As the tree is constructed using these methods, a reference to size can be easily maintained.


## Time complexity

### Size O(1)
Maintain a size value that increases on insert and decreases on delete

### Traversal O(n)
Inorder: Left → Root → Right. The `__iter__` method returns the inorder traversal. Due to the `BST` structure and ordering, inorder traversal for a tree returns a sorted list. 

### Insert O(h)
Insertion can be done recursively. The private `_insert` method must return the root of the sub-tree so it can be reconnected properly. The method creates a new Node only when it reaches an empty position.

### Delete O(h)
Delete can be done recursively. As for the insertion method, the root of the subtree is returned as it can be modified or needs to be re-connected to the tree. There are 3 cases: delete a leaf, delete a node with one child and delete a node with 2 children. 

If the deleted node is a leaf, the reference to that last node can simply be removed. If a node has one child, the node is removed and its child takes its place in the tree. The parent reference is updated accordingly.

The more intricate case is deleting a node with 2 children. In this implementation, the node is replaced by the smallest value of the right subtree: the inorder successor. This guarantee that the new node greater than every value in the left subtree and smaller than every remaining value in the right subtree. The node value is updated and then the smallest node in right sub-tree is deleted recursively. By definition the successor cannot have a left child, but it can have a right child.

The alternative option is to take the largest value of the left subtree.

### Max and Min O(h)
Max and Min values can be found recursively only visiting the right or left sub-tree respectively. For a fully unbalanced tree the complexity would be O(n)

## Auxiliary Complexity
The general complexity of the methods is O(h), for a sufficiently balanced tree this corresponds to O(log(n)) when perfectly unbalanced tree would have a complexity of O(n).