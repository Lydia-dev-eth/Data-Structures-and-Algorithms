# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        def depth(node):

            # An empty node has height 0 and diameter 0.
            if not node:
                return 0, 0

            # Recursively calculate the left subtree's height and diameter.
            left_height, left_diameter = depth(node.left)

            # Recursively calculate the right subtree's height and diameter.
            right_height, right_diameter = depth(node.right)

            # Calculate the diameter passing through the current node.
            current_diameter = left_height + right_height

            # Find the largest diameter among the left subtree,
            # right subtree, and the path passing through the current node.
            max_diameter = max(
                left_diameter,
                right_diameter,
                current_diameter
            )

            # Return the current subtree's height and maximum diameter.
            return 1 + max(left_height, right_height), max_diameter

        # Calculate the height and diameter of the entire tree.
        _, diameter = depth(root)

        return diameter


# Time Complexity: O(n) — every node is visited once.
# Space Complexity: O(h) — recursive call stack.
# Balanced Tree: O(log n) auxiliary space.
# Worst-case (unbalanced tree): O(n) auxiliary space.
