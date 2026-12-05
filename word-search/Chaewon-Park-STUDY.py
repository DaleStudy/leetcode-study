#다른 풀이 이어서 고민할 것!

#2번째 (stack으로 DFS)
# Time: O(m * n * 3^L * L), Space: O(L^2) - L: word 길이
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        dxs, dys = [1, 0, -1, 0], [0, 1, 0, -1]
        m, n = len(board), len(board[0])

        def in_range(x, y):
            return 0 <= x < m and 0 <= y < n  # 리뷰 피드백 후 수정 (비교 연산자 이어 쓰기)

        for i in range(m):
            for j in range(n):
                if board[i][j] != word[0]:
                    continue
                stack = []
                stack.append((i, j, 0, {(i, j)}))  # (x, y, word_idx, 지금 경로에서 지나온 칸들)
                while stack:
                    x, y, word_idx, path = stack.pop()  # 리뷰 피드백 후 수정 (index -> word_idx, board 좌표 i, j와 구분)
                    if word_idx == len(word) - 1:
                        return True
                    for k in range(4):
                        nx, ny = x + dxs[k], y + dys[k]
                        if in_range(nx, ny) and (nx, ny) not in path and board[nx][ny] == word[word_idx + 1]:
                            stack.append((nx, ny, word_idx + 1, path | {(nx, ny)}))  # 갈림길마다 새 집합
        return False





# 실패 로그

#반례:
#[["A","B","C","E"],["S","F","E","S"],["A","D","E","E"]]
#word="ABCESEEEFS"
# 오류 : 실패한 경로까지 visit에 들어가

# class Solution:
#     def exist(self, board: list[list[str]], word: str) -> bool:
#         dxs, dys = [1, 0, -1, 0], [0, 1, 0, -1]
#         m, n = len(board), len(board[0])

#         def in_range(x, y):
#             return 0 <= x and x < m and 0 <= y and y < n

#         for i in range(m):
#             for j in range(n):
#                 if board[i][j] != word[0]:
#                     continue
#                 index = 0
#                 visit = set()
#                 stack = []
#                 stack.append((i, j, index))
#                 while stack:
#                     x, y, index = stack.pop()
#                     if index == len(word) - 1:
#                         return True
#                     visit.add((x, y))
#                     for k in range(4):
#                         nx, ny = x + dxs[k], y + dys[k]
#                         if in_range(nx, ny) and (nx, ny) not in visit and board[nx][ny] == word[index + 1]:
#                             stack.append((nx, ny, index + 1))
#         return False
