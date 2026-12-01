# Path Sum II

> LeetCode 113 — Binary Tree / DFS / Recursion / Backtracking

## Problem

Given the root of a binary tree and an integer `targetSum`, return all root-to-leaf paths where the sum of the node values in each path equals `targetSum`.

A **leaf** is a node that has no left or right children.

Return the paths as a list of lists.

### Example 1

```text
Input:
root = [5,4,8,11,null,13,4,7,2,5,1]
targetSum = 22

Output:
[[5,4,11,2],[5,8,4,5]]
```

The tree looks like:

```text
          5
         / \
        4   8
       /   / \
     11   13  4
    / \       / \
   7   2     5   1
```

There are two valid root-to-leaf paths.

First path:

```text
5 → 4 → 11 → 2
```

The sum is:

```text
5 + 4 + 11 + 2 = 22
```

Second path:

```text
5 → 8 → 4 → 5
```

The sum is:

```text
5 + 8 + 4 + 5 = 22
```

Therefore, we return:

```python
[[5,4,11,2], [5,8,4,5]]
```

### Example 2

```text
Input:
root = [1,2,3]
targetSum = 5

Output: []
```

The tree looks like:

```text
    1
   / \
  2   3
```

The possible root-to-leaf paths are:

```text
1 → 2 = 3
1 → 3 = 4
```

Neither path adds up to `5`.

Therefore, we return an empty list:

```python
[]
```

### Example 3

```text
Input:
root = [1,2]
targetSum = 0

Output: []
```

There is no root-to-leaf path whose sum equals `0`.

Therefore, we return an empty list.

---

## Approach — Recursive DFS + Backtracking

The key idea is to explore every possible root-to-leaf path while keeping track of the current path and the remaining target sum.

Whenever we reach a leaf, we check whether the current path adds up to the target.

If it does, we save a copy of that path.

After exploring a subtree, we remove the current node from the path. This is called **Backtracking**.

The solution uses three variables:

```python
result = []
path = []
```

And a recursive helper function:

```python
dfs(node, remaining)
```

Where:

- `result` stores all valid root-to-leaf paths.
- `path` stores the current path being explored.
- `node` represents the current tree node.
- `remaining` represents the target sum that still needs to be matched.

The main idea is:

```text
          Root
            |
       Add to Path
            |
       Explore DFS
            |
       Reach a Leaf?
            |
       ┌────┴────┐
      Yes        No
       |          |
 Check Sum     Continue
       |       Exploring
       ↓          |
 Save Path       |
       |          |
       └────┬─────┘
            |
        Backtrack
            |
      Remove Last Node
            |
      Explore Next Path
```

## Step 1 — Initialize the Result and Path

```python
result = []
path = []
```

We create two lists.

**`result`**

Stores all the valid paths that we find.

**`path`**

Stores the nodes belonging to the current path being explored.

For example:

```text
result = []

path = []
```

As we traverse the tree, we add and remove values from `path`.

Whenever we find a valid path, we save a copy inside `result`.

## Step 2 — Check if the Node Is Empty

```python
if not node:
    return
```

If the current node is `None`, there is nothing to explore.

We simply return.

This is the base case that stops the recursion.

For example:

```text
    5
   /
 None
```

When we try to visit the left child, we encounter `None`.

So the recursive call stops.

## Step 3 — Add the Current Node to the Path

```python
path.append(node.val)
```

Whenever we visit a node, we add its value to the current path.

For example:

```text
    5
   /
  4
 /
11
```

As we explore the tree:

```python
path = [5]
```

Then:

```python
path = [5,4]
```

Then:

```python
path = [5,4,11]
```

The path always represents the nodes from the root to the current node.

## Step 4 — Check if the Current Node Is a Leaf

```python
if node.left is None and node.right is None:
```

A leaf is a node that has no left or right children.

Why do we check this?

Because the problem asks specifically for **root-to-leaf paths**.

We cannot save a path just because its sum matches the target at an internal node.

We must reach a leaf.

For example:

```text
       5
      / \
     4   8
```

Node `5` is not a leaf because it has children.

Therefore, even if its value matches the target, we must continue exploring.

## Step 5 — Check Whether the Path Sum Matches

```python
if remaining == node.val:
    result.append(path[:])
```

When we reach a leaf, we check whether its value equals the remaining target.

Why?

Because the values of all previous nodes have already been subtracted from `remaining`.

For example:

```text
5 → 4 → 11 → 2
```

Suppose:

```python
targetSum = 22
```

The remaining sum changes as we travel:

```text
22 - 5  = 17
17 - 4  = 13
13 - 11 = 2
```

At the leaf `2`:

```python
remaining == node.val
```

Therefore:

```python
2 == 2
```

This is true.

We have found a valid path.

### Why Use `path[:]`?

```python
result.append(path[:])
```
