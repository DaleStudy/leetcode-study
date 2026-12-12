# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Time: O(n) | Space: O(h)
    def dfs(self, node: TreeNode, depth):
        if not node:
            return
        if self.result < depth:
            self.result = depth
        if node.left:
            self.dfs(node.left, depth + 1)
        if node.right:
            self.dfs(node.right, depth + 1)

    def maxDepth(self, root: TreeNode | None) -> int:
        self.result = 0

        if not root:
            return self.result

        self.dfs(root, 1)
        return self.result

