"""
# https://leetcode.com/problems/maximum-depth-of-binary-tree/

시간 복잡도 : O(n)
공간 복잡도 : O(n)
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
            
        answer = 0
        stack = [(root, 1)]

        while stack:
            cur, depth = stack.pop()
            answer = max(answer, depth)

            if cur.left:
                stack.append((cur.left, depth+1))
            if cur.right:
                stack.append((cur.right, depth+1))

        return answer
