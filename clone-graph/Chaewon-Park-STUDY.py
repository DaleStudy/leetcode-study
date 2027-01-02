"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional


# 풀이2) 풀이1의 dfs를 없애고 cloneGraph 자체를 재귀 호출
# copies를 cloneGraph 안에 두면 재귀 호출마다 빈 dict로 새로 만들어지므로 __init__에서 self.copies로 한 번만 생성
# 나머지 흐름(이미 복제했으면 반환, 새 노드를 먼저 저장, neighbor마다 재귀로 복제본 연결)은 풀이1과 같음
# Time: O(V + E), Space: O(V)
class Solution:
    def __init__(self):
        self.copies = {}             # key: 원본 노드, value: 복제본 노드

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        if node in self.copies:
            return self.copies[node]

        clone = Node(node.val)
        self.copies[node] = clone

        for neighbor in node.neighbors:
            clone.neighbors.append(self.cloneGraph(neighbor))

        return clone


# 풀이1) DFS + dict
# copies: key는 원본 노드, value는 그 복제본
#   set이 아닌 dict인 이유: 이미 방문했는지뿐 아니라, 이웃에 연결할 복제본 객체를 꺼내야 해서
# dfs(node)는 node의 복제본을 돌려줌
#   1. 이미 복제한 노드면 copies에서 꺼내 바로 반환
#   2. 처음이면 같은 val로 새 노드를 만들고 copies에 먼저 저장
#      (먼저 저장해야 1 -> 2 -> 1처럼 되돌아왔을 때 다시 만들지 않고 끝남)
#   3. 원본의 neighbor마다 dfs(neighbor)로 neighbor의 복제본을 받아 새 노드의 neighbors에 붙임
# Time: O(V + E), Space: O(V)
# class Solution:
#     def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
#         if not node:
#             return None
#
#         copies = {}                  # key: 원본 노드, value: 복제본 노드
#
#         def dfs(node):
#             if node in copies:
#                 return copies[node]
#
#             clone = Node(node.val)
#             copies[node] = clone
#
#             for neighbor in node.neighbors:
#                 clone.neighbors.append(dfs(neighbor))
#
#             return clone
#
#         return dfs(node)
