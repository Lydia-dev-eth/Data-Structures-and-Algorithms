# Diameter of Binary Tree

> LeetCode 543 — Binary Tree / DFS / Recursion / Postorder Traversal

## Problem

Given the root of a binary tree, return the length of its diameter.

The **diameter** of a binary tree is the length of the longest path between any two nodes in the tree.

The path does not necessarily have to pass through the root.

The length of a path is measured by the number of edges between the nodes, not the number of nodes.

### Example 1

```text
Input:  root = [1,2,3,4,5]

Output: 3
```

The tree looks like:

```text
        1
       / \
      2   3
     / \
    4   5
```

The longest path is:

```text
4 → 2 → 1 → 3
```

It contains 4 nodes but only 3 edges.

Therefore, the diameter is:

```text
3
```

### Example 2

```text
Input:  root = [1,2]

Output: 1
```

The tree looks like:

```text
    1
   /
  2
```

The longest path contains one edge.

Therefore:

```text
1
```

---

## Approach — Recursive DFS (Postorder Traversal)

The key idea is to calculate the height and diameter of every subtree using recursion.

Instead of calculating the height separately and then calculating the diameter, we calculate both values together.

The solution uses a helper function:

```python
depth(node)
```

This function returns two values:

```python
return height, diameter
```

Where:

- `height` is the height of the current subtree.
- `diameter` is the maximum diameter found inside the current subtree.

At every node, we:

1. Calculate the height and diameter of the left subtree.
2. Calculate the height and diameter of the right subtree.
3. Calculate the diameter passing through the current node.
4. Find the maximum diameter among the three possibilities.
5. Return the current height and maximum diameter.

The important formulas are:

```python
current_diameter = left_height + right_height
```

And:

```python
max_diameter = max(
    left_diameter,
    right_diameter,
    current_diameter
)
```

The main idea is:

```text
             Current Node
                  |
          ┌───────┴───────┐
          ↓               ↓
      Left Subtree    Right Subtree
          ↓               ↓
      Left Height     Right Height
      Left Diameter   Right Diameter
          └───────┬───────┘
                  ↓
        Calculate Current Diameter
                  ↓
       Find Maximum of Three Values
                  ↓
          Return Height and Diameter
```

## Step 1 — Check if the Node Is Empty

```python
if not node:
    return 0, 0
```

If the current node is `None`, there is no subtree to explore.

Therefore, we return two values:

```python
(0, 0)
```

Where:

- Height = `0`
- Diameter = `0`

This is the base case that stops the recursion.

For example:

```text
    1
   / \
 None None
```

Both children are empty.

So their recursive calls return:

```python
left_height = 0
left_diameter = 0

right_height = 0
right_diameter = 0
```

**Important:** We measure height using the number of nodes, but diameter using the number of edges. This is why an empty node has both height and diameter equal to `0`.

## Step 2 — Calculate the Left Subtree

```python
left_height, left_diameter = depth(node.left)
```

We recursively calculate two things about the left subtree:

- Its height.
- Its maximum diameter.

For example:

```text
       1
      /
     2
    / \
   4   5
```

The left subtree rooted at `2` has:

```text
    2
   / \
  4   5
```

Its height is:

```text
2
```

Its diameter is:

```text
2
```

Because the longest path is:

```text
4 → 2 → 5
```

It contains 2 edges.

Therefore:

```python
left_height = 2
left_diameter = 2
```

We calculate both values using a single recursive call.

## Step 3 — Calculate the Right Subtree

```python
right_height, right_diameter = depth(node.right)
```

Similarly, we calculate the height and diameter of the right subtree.

For example:

```text
       1
      / \
     2   3
        / \
       6   7
```

The right subtree rooted at `3` has:

```text
    3
   / \
  6   7
```

Its height is:

```text
2
```

Its diameter is:

```text
2
```

Therefore:

```python
right_height = 2
right_diameter = 2
```

Now we have information about both subtrees.

## Step 4 — Calculate the Current Diameter

```python
current_diameter = left_height + right_height
```

This is the most important part of the algorithm.

The diameter passing through the current node is the sum of the heights of its left and right subtrees.

Why?

Because the longest path passing through the current node can connect:

- The deepest node in the left subtree.
- The current node.
- The deepest node in the right subtree.

For example:

```text
       1
      / \
     2   3
    / \
   4   5
```

At node `1`:

```python
left_height = 2
right_height = 1
```

Therefore:

```python
current_diameter = 2 + 1
```

Result:

```text
3
```

The longest path passing through node `1` is:

```text
4 → 2 → 1 → 3
```

It contains 3 edges.

**Important:** We add the two heights directly because they count the edges extending from the current node toward the deepest nodes on each side.

## Step 5 — Find the Maximum Diameter

```python
max_diameter = max(
    left_diameter,
    right_diameter,
    current_diameter
)
```

This is another important part of the algorithm.

The longest path in a binary tree can exist in three different places:

1. Completely inside the left subtree.
2. Completely inside the right subtree.
3. Pass through the current node.

We must consider all three possibilities.

### Case 1 — Diameter Inside the Left Subtree

```text
        1
       /
      2
     / \
    4   5
   / \
  6   7
```

The longest path may be entirely inside the left subtree.

We must preserve `left_diameter`.

### Case 2 — Diameter Inside the Right Subtree

```text
       1
        \
         2
        / \
       3   4
          / \
         5   6
```

The longest path may be entirely inside the right subtree.

We must preserve `right_diameter`.

### Case 3 — Diameter Passes Through the Current Node

```text
       1
      / \
     2   3
    /
   4
```

The longest path may connect the deepest nodes from both subtrees through node `1`.

We calculate it using:

```python
left_height + right_height
```

Therefore, we take the maximum:

```python
max_diameter = max(
    left_diameter,
    right_diameter,
    current_diameter
)
```

This guarantees that we never lose a larger diameter discovered in a previous recursive call.

## Step 6 — Return the Height and Diameter

```python
return 1 + max(left_height, right_height), max_diameter
```

We return two values.

### First: Calculate the Height

```python
1 + max(left_height, right_height)
```

The height of the current subtree is one plus the maximum height of its children.

Why?

Because we count the current node and then follow the deeper subtree.

For example:

```python
left_height = 2
right_height = 1
```

We calculate:

```python
1 + max(2,1)
```

Result:

```text
3
```

### Second: Return the Maximum Diameter

```python
max_diameter
```

This is the largest diameter found anywhere inside the current subtree.

We return it so that the parent node can compare it with its own possible diameter.

**Important:** We return the height and diameter separately because they serve different purposes.

- Height helps the parent calculate a diameter passing through it.
- Diameter tells the parent the largest path already found inside the subtree.

## Step 7 — Calculate the Diameter of the Entire Tree

```python
_, diameter = depth(root)

return diameter
```

We start the recursive calculation from the root.

The helper returns:

```python
(height, diameter)
```

But the problem only asks for the diameter.

Therefore, we use:

```python
_
```

to ignore the height and keep the diameter.

Finally:

```python
return diameter
```

---

## Why Does This Work?

The key idea is that the diameter of a binary tree can be found by combining information from its left and right subtrees.

For every node, we calculate:

```python
current_diameter = left_height + right_height
```

However, the longest path does not necessarily pass through the current node.

It might already exist inside either subtree.

Therefore:

```python
max_diameter = max(
    left_diameter,
    right_diameter,
    current_diameter
)
```

We handle three situations:

### Case 1 — The Diameter Is in the Left Subtree

We preserve the maximum diameter returned by the left recursive call.

### Case 2 — The Diameter Is in the Right Subtree

We preserve the maximum diameter returned by the right recursive call.

### Case 3 — The Diameter Passes Through the Current Node

We combine the left and right heights:

```python
left_height + right_height
```

By considering all three possibilities at every node, we guarantee that the largest diameter is eventually found.

This is why we use **Postorder DFS**: we must calculate the children's information before calculating the result for their parent.

---

## Example Walkthrough

Consider:

```python
root = [1,2,3,4,5]
```

The tree looks like:

```text
        1
       / \
      2   3
     / \
    4   5
```

Initially:

```python
depth(root)
```

We start at node `1`.

### Step 1 — Visit Node 1

Before calculating anything about node `1`, we recursively explore its children.

First:

```python
depth(root.left)
```

### Step 2 — Visit Node 2

Node `2` has two children:

```text
    2
   / \
  4   5
```

We calculate its left and right subtree information.

### Step 3 — Visit Node 4

Node `4` has no children.

Both recursive calls return:

```python
(0, 0)
```

Therefore:

```python
left_height = 0
right_height = 0
```

Calculate:

```python
current_diameter = 0 + 0
```

And:

```python
max_diameter = 0
```

Return:

```python
(1, 0)
```

Node `4` has height `1` and diameter `0`.

### Step 4 — Visit Node 5

Node `5` also has no children.

It returns:

```python
(1, 0)
```

### Step 5 — Calculate Node 2

Now node `2` has:

```python
left_height = 1
left_diameter = 0

right_height = 1
right_diameter = 0
```

Calculate the diameter passing through node `2`:

```python
current_diameter = 1 + 1
```

Result:

```text
2
```

Now:

```python
max_diameter = max(0, 0, 2)
```

Result:

```text
2
```

Calculate its height:

```python
1 + max(1,1)
```

Result:

```text
2
```

Node `2` returns:

```python
(2, 2)
```

### Step 6 — Calculate Node 3

Node `3` has no children.

It returns:

```python
(1, 0)
```

### Step 7 — Calculate Node 1

Now we have:

```python
left_height = 2
left_diameter = 2

right_height = 1
right_diameter = 0
```

Calculate the diameter passing through node `1`:

```python
current_diameter = 2 + 1
```

Result:

```text
3
```

Now compare all three possibilities:

```python
max_diameter = max(2, 0, 3)
```

Result:

```text
3
```

Finally, the height is:

```python
1 + max(2,1) = 3
```

Node `1` returns:

```python
(3,3)
```

The final result is:

```python
3
```

The longest path is:

```text
4 → 2 → 1 → 3
```

It contains 3 edges.

---

## Complexity

### Time Complexity

**`O(n)`**

Every node in the binary tree is visited exactly once.

At each node, we perform constant-time operations:

- Calculate the left subtree height and diameter.
- Calculate the right subtree height and diameter.
- Calculate the current diameter.
- Find the maximum diameter.
- Calculate the current height.

Therefore:

```text
O(n)
```

Where `n` is the total number of nodes.

### Space Complexity

**`O(h)` auxiliary space**

The solution uses recursion.

Each recursive call remains on the call stack until its execution finishes.

The maximum recursion depth depends on the height of the tree.

For a balanced binary tree:

```text
O(log n)
```

For a completely unbalanced tree:

```text
O(n)
```

Therefore:

```text
Recursive Call Stack: O(h)

Balanced Tree: O(log n)
Worst Case:    O(n)
```

The algorithm does not create additional lists or data structures to store the tree information.

---

## Comparison

| Approach | Time | Auxiliary Space | Main Idea |
|---|---|---|---|
| Brute Force | `O(n²)` | `O(h)` | Recalculate subtree heights repeatedly |
| Recursive DFS | `O(n)` | `O(h)` | Calculate height and diameter together |
| Iterative DFS | `O(n)` | `O(n)` worst case | Use a stack and postorder traversal |

The solution in `solution.py` uses **Recursive DFS with Postorder Traversal**.

---

## Key Insight

The main insight is:

> **The diameter passing through a node is the sum of the heights of its left and right subtrees, but the maximum diameter may also exist entirely inside either subtree.**

The important formulas are:

```python
current_diameter = left_height + right_height
```

```python
max_diameter = max(
    left_diameter,
    right_diameter,
    current_diameter
)
```

And:

```python
height = 1 + max(left_height, right_height)
```

The important pattern is:

```text
         Current Node
               |
        Explore Children
               |
       ┌───────┴───────┐
       ↓               ↓
   Left Height    Right Height
   Left Diameter  Right Diameter
       └───────┬───────┘
               ↓
       Calculate Diameter
          Through Node
               ↓
       Compare Three Values
               ↓
       Return Height and
          Max Diameter
```

This is a classic example of using **Postorder DFS to solve a tree problem by returning multiple values from each recursive call**.

---

## What I Learned

- How to calculate the diameter of a binary tree.
- How to use DFS with postorder traversal.
- Why the diameter does not necessarily pass through the root.
- How to calculate the height of a subtree.
- Why the diameter through a node equals the sum of its left and right heights.
- Why we must compare the left diameter, right diameter, and current diameter.
- How to return multiple values from a recursive function.
- How to calculate height and diameter in a single traversal.
- Why the optimized solution takes `O(n)` instead of `O(n²)`.
- How tree height determines recursive call stack space.

---

## Related Concepts

- Binary Trees
- Binary Tree Diameter
- Tree Height
- Depth-First Search (DFS)
- Postorder Traversal
- Recursion
- Divide and Conquer
- Recursive Call Stack
- Multiple Return Values
- Tree Problems
- Time Complexity
- Space Complexity
