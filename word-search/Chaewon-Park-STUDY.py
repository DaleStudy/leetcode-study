#3번째 (stack으로 DFS) - 리뷰 피드백 후 수정 (경로마다 path를 복사하는 대신 board에 '*'로 방문 표시 후 복구)
#리뷰 피드백 이후  수정 풀이
# 전반적인 풀이 흐름
# 1. word[0]과 같은 칸에서만 시작
# 2. stack에 탐색 항목(False)과 복구 항목(True)을 같이 넣음
# 3. 탐색 항목: 마지막 글자면 True, 아니면 '*'로 표시 -> 복구 항목 push -> 다음 글자와 같은 이웃 push
#    이미 지나온 칸은 '*'라서 글자 비교에서 걸러짐 (path 집합 필요 없음)
# 4. 복구 항목: 이웃보다 먼저 넣어서 그 칸에서 나아가는 길을 다 본 뒤에 pop됨 -> 원래 글자로 되돌림
# 5. while이 끝나면 board는 원래대로 돌아와 있으니 다음 시작점으로, 다 실패하면 False
# Time: O(m * n * 3^L), Space: O(L) - L: word 길이
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        dxs, dys = [1, 0, -1, 0], [0, 1, 0, -1]
        m, n = len(board), len(board[0])

        def in_range(x, y):
            return 0 <= x < m and 0 <= y < n

        for i in range(m):
            for j in range(n):
                if board[i][j] != word[0]:
                    continue
                stack = []
                stack.append((False, i, j, 0))  # (복구 항목인지, x, y, word_idx)
                while stack:
                    is_restore, x, y, word_idx = stack.pop()
                    if is_restore:  # 이 칸으로부터 연결되는 길은 다 탐색완료하였으므로 원래 글자로
                        board[x][y] = word[word_idx]
                        continue
                    if word_idx == len(word) - 1:
                        return True
                    board[x][y] = '*' 
                    stack.append((True, x, y, word_idx))  # 이웃보다 먼저 넣어야 제일 나중에 나옴
                    for k in range(4):
                        nx, ny = x + dxs[k], y + dys[k]
                        if in_range(nx, ny) and board[nx][ny] == word[word_idx + 1]:
                            stack.append((False, nx, ny, word_idx + 1))
        return False


#2번째 (stack으로 DFS)
# Time: O(m * n * 3^L * L), Space: O(L^2) - L: word 길이
# class Solution:
#     def exist(self, board: list[list[str]], word: str) -> bool:
#         dxs, dys = [1, 0, -1, 0], [0, 1, 0, -1]
#         m, n = len(board), len(board[0])

#         def in_range(x, y):
#             return 0 <= x < m and 0 <= y < n  # 리뷰 피드백 후 수정 (비교 연산자 이어 쓰기)

#         for i in range(m):
#             for j in range(n):
#                 if board[i][j] != word[0]:
#                     continue
#                 stack = []
#                 stack.append((i, j, 0, {(i, j)}))  # (x, y, word_idx, 지금 경로에서 지나온 칸들)
#                 while stack:
#                     x, y, word_idx, path = stack.pop()  # 리뷰 피드백 후 수정 (index -> word_idx, board 좌표 i, j와 구분)
#                     if word_idx == len(word) - 1:
#                         return True
#                     for k in range(4):
#                         nx, ny = x + dxs[k], y + dys[k]
#                         if in_range(nx, ny) and (nx, ny) not in path and board[nx][ny] == word[word_idx + 1]:
#                             stack.append((nx, ny, word_idx + 1, path | {(nx, ny)}))  # 갈림길마다 새 집합
#         return False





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
