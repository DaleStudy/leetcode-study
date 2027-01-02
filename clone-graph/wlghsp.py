class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

from typing import Optional

"""
V: 정점의 개수
E: 간선의 개수

TC: O(V + E)
SC: O(V) - 반환 그래프 제외
"""
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        self.cloned = {}
        return self.dfs(node)
    
    def dfs(self, node):
        if not node:
            return None
        if node in self.cloned:
            return self.cloned[node]
        copy = Node(node.val)
        self.cloned[node] = copy
        for neighbor in node.neighbors:
            copy.neighbors.append(self.dfs(neighbor))
        return copy

from collections import deque

class SolutionBFS:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        cloned = {node : Node(node.val)}
        queue = deque([node])

        while queue:
            cur = queue.popleft()
            copy = cloned[cur]
            for neighbor in cur.neighbors:
                if neighbor not in cloned:
                    cloned[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)

                copy.neighbors.append(cloned[neighbor])                

        return cloned[node]
