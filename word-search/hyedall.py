"""
https://leetcode.com/problems/word-search/description/

시간 복잡도 : O(m * n * 3^L * L)
공간 복잡도 : O(m * n + L^2)
"""

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        n, m = len(board[0]), len(board)

        # 상, 하, 좌, 우
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

        stack = []

        # 시작점 탐색
        for i in range(n):
            for j in range(m):
                if board[j][i] == word[0]:
                    stack.append((i, j, 0, {(i, j)}))

        while stack:
            x, y, index, visited = stack.pop()

            if index == len(word) - 1:
                return True

            for dx, dy in directions:
                nx = x + dx
                ny = y + dy

                if (0 <= nx < n) and (0 <= ny < m):
                    if (nx, ny) not in visited:
                        if board[ny][nx] == word[index + 1]:
                            stack.append((
                                nx,
                                ny,
                                index + 1,
                                visited | {(nx, ny)}
                            ))

        return False
