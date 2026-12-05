# TC: O(n), 트리의 모든 노드 방문, 노드 방문 시 시간 복잡도 O(1)
# SC: O(h), 트리의 높이만큼 left_acc와 right_acc가 O(1)만큼 공간을 차지함

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root == None:
            return 0

        # 좌쪽으로 가는 경우와, 우측으로 가는 경로 따로 계산해야함
        def explore(tree_node: TreeNode | None, acc: int):
            left_acc = acc
            right_acc = acc

            if tree_node.left != None:
                left_acc = explore(tree_node.left, acc + 1)

            if tree_node.right != None:
                right_acc = explore(tree_node.right, acc + 1)
            
            return max(left_acc, right_acc)
            
        return explore(root, 1)

