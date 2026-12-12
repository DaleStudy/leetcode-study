# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# 재귀 
# Time: O(n) - 모든 노드를 한 번씩 방문, Space: O(h) h(트리 높이)
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        def dfs(node):
            if node is None:
                return 0
            left=dfs(node.left)
            right=dfs(node.right)
            return 1+max(left,right) # 자기 자신을 포함해야하므로 +1
        return dfs(root)
        
