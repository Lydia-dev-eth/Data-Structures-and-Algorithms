# Problem Set 4

> MIT 6.006 — Introduction to Algorithms

## Overview

This problem set focuses on binary search trees and AVL balance, heaps and priority queues, database design with several data structures working together, subtree augmentation, and a sweep-line algorithm built on an augmented Set AVL Tree.

The problems combine drawing and tracing by hand with data-structure design. The programming portion implements `tastiest_slice(toppings)`, including the augmented tree from part (b).

## Topics

* Binary search trees: insert, delete, skew, rotations
* AVL height balance
* Max-heaps and min-heaps, bottom-up heap building
* Priority queues and removal by position
* Database design with heaps, hash tables, and trees
* Subtree augmentation (sums, products, prefix maxima)
* Sweeping a line over points and using a tree as the state
* Time and space complexity

## Problems

| # | Focus                | Main Concepts                                      | Status |
| - | -------------------- | -------------------------------------------------- | ------ |
| 1 | Binary tree practice | Skew, insert/delete, rotations                     | ✅      |
| 2 | Heap practice        | Max-heap, min-heap, fixing a heap with swaps       | ✅      |
| 3 | Gardening contest    | Heap build, `delete_max`, heap traversal           | ✅      |
| 4 | Solar supply         | Heap + hash tables + trees working together        | ✅      |
| 5 | Robot wrangling      | Subtree augmentation with ordered matrix products  | ✅      |
| 6 | Pizza optimization   | Prefix-sum augmentation, sweep line                | ✅      |

## Problem 1 — Binary Tree Practice

* **(a)** Nodes `16` (skew `+2`) and `37` (skew `−2`) are not height-balanced.
* **(b)** Apply `insert(2)`, `delete(49)`, `delete(35)`, `insert(85)`, `delete(84)` one after another without rotations. Deleting `84` can use its predecessor `64` or its successor `85`.
* **(c)** Rotating `16` in either direction leaves the tree unbalanced. Rotating `37` right gives a height-balanced tree, and rotating it left is not possible.

## Problem 2 — Heap Practice

| Array                    | Result                                   |
| ------------------------ | ---------------------------------------- |
| `[4, 12, 8, 21, 14, 9, 17]` | Min-heap                              |
| `[701, 253, 24, 229, 17, 22]` | Max-heap                            |
| `[2, 9, 13, 8, 0, 2]`    | Neither; three swaps make a min-heap     |
| `[1, 3, 6, 5, 4, 9, 7]`  | Min-heap                                 |

## Problem 3 — Gardening Contest

* **(a)** Build a max-heap in `O(|A|)` and call `delete_max` `k` times: `O(|A| + k log |A|)`.
* **(b)** Search the heap from the root and stop at any node with score `≤ x`. It visits only `O(n_x)` nodes.

### Main concepts

* Bottom-up heap building
* Using the heap property to prune a search

## Problem 4 — Solar Supply

A database with three structures: a max-heap of farms keyed on available capacity, a hash table from building name to its farm and demand, and a hash table from farm address to its own tree of buildings.

### Complexity

| Operation      | Complexity                    |
| -------------- | ----------------------------: |
| `initialize`   |               expected `O(n)` |
| `power_on`     | expected amortized `O(log n)` |
| `power_off`    | expected amortized `O(log n)` |
| `customers`    |               expected `O(k)` |

## Problem 5 — Robot Wrangling

Store the matrices in a balanced tree in joint order. Each node keeps the ordered product of its subtree, `P = P_left · M · P_right`, so the order of multiplication is respected.

### Complexity

| Operation               | Complexity (worst case) |
| ----------------------- | ----------------------: |
| `initialize`            |                  `O(n)` |
| `update_joint`          |              `O(log n)` |
| `full_transformation`   |                  `O(1)` |

## Problem 6 — πz²a Optimization

Find the tastiest slice of a pizza: the best point `(x, y)` where the slice is everything with `x_i ≤ x` and `y_i ≤ y`.

### Parts

* **(a)** Some tastiest slice has its corner at a topping's `x` and a topping's `y`.
* **(b)** Augment a Set AVL Tree with `sum`, `max_prefix`, and `max_prefix_key` so `max_prefix()` runs in `O(1)`.
* **(c)** Sort by `x`, insert each topping into the tree keyed by `y`, and query `max_prefix()` after each insert. Worst-case `O(n log n)`.
* **(d)** Implement `tastiest_slice(toppings)` in Python.

## Files

```text
 ps4/
├── ps4-solutions.tex
├── tastiest_slice.py
├── Set_AVL_Tree.py
├── AVL_Tree.py
├── macros-sp20.tex
└── tests.py
```

* `README.md` — overview and notes for this problem set
* `ps4-solutions.tex` — completed written solutions using the MIT LaTeX template
* `tastiest_slice.py` — programming implementation using the MIT Python template
* `Set_AVL_Tree.py`, `AVL_Tree.py` — provided tree code (not modified)
* `tests.py` — provided tests for the programming portion
* `macros-sp20.tex` — provided MIT LaTeX macros used by the template

## Key Takeaways

* Skew and rotations show where an AVL tree is unbalanced and how one rotation can fix it.
* A heap can be built in `O(n)`, and the heap property lets a search skip whole subtrees.
* A database often needs several structures that point to each other, such as a heap with positions stored in a hash table.
* Augmenting every node with a value computed from its children gives new `O(1)` queries without changing the update cost.
* A sweep line turns a two-dimensional problem into a sequence of one-dimensional tree updates.

## Related Material

### MIT 6.006

* Lectures covering binary trees and AVL trees
* Priority queues and heaps
* Augmentation of trees

### LeetCode

Related topics for later practice:

* [Heaps](../../leetcode/heaps/)
* [Binary Trees](../../leetcode/binary-trees/)
* [Sweep Line](../../leetcode/sweep-line/)

## Reflection

### What was difficult?

Keeping the multiplication order correct in the robot arm tree, and handling all three cases when computing the best prefix at a node.

### What became clearer?

How an augmentation stored at each node can answer a question about the whole tree in `O(1)`, and how a sweep reduces a 2D problem to updates on a 1D tree.

### What would I revisit?

* Heap removal by position
* Deletion in binary search trees with two children
* Choosing data structures to meet exact running times

## Status

* [x] Written solutions completed
* [x] Programming solutions completed
* [x] Complexity analyzed
* [ ] Concepts reviewed

**Status:** 🔄 In Progress
