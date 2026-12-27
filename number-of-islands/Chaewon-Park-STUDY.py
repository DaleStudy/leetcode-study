
# 풀이4) 인라인 - add_land, expand_island를 없애고 while 안에 직접 작성해 흐름을 한눈에
# 바깥 for문의 i와 겹치지 않게 방향 변수는 d 사용
# Time: O(m * n), Space: O(m * n) - 최악의 경우 stack
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        stack = []
        m, n = len(grid), len(grid[0])

        def in_range(x, y):
            return 0 <= x < m and 0 <= y < n
        num = 0

        dxs, dys = [1, 0, -1, 0], [0, 1, 0, -1]
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    num += 1
                    grid[i][j] = "X"
                    stack.append((i, j))
                    while stack:
                        x, y = stack.pop()
                        for d in range(4):
                            nx, ny = x + dxs[d], y + dys[d]
                            if not in_range(nx, ny):
                                continue
                            if grid[nx][ny] != "1":
                                continue
                            grid[nx][ny] = "X"
                            stack.append((nx, ny))
        return num








# 풀이3) 리팩터링 - Replace Nested Conditional with Guard Clauses
# expand_island에서 범위 밖, "1"이 아닌 칸을 continue로 먼저 걸러 내고 add_land는 들여쓰기 없이 마지막에
# Time: O(m * n), Space: O(m * n) - 최악의 경우 stack
# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:
#         stack = []
#         m, n = len(grid), len(grid[0])

#         def in_range(x, y):
#             return 0 <= x < m and 0 <= y < n
#         num = 0

#         def add_land(x, y):
#             grid[x][y] = "X"
#             stack.append((x, y))

#         def expand_island(x, y):
#             for i in range(4):
#                 nx, ny = x + dxs[i], y + dys[i]
#                 if not in_range(nx, ny):
#                     continue
#                 if grid[nx][ny] != "1":
#                     continue
#                 add_land(nx, ny)

#         dxs, dys = [1, 0, -1, 0], [0, 1, 0, -1]
#         for i in range(m):
#             for j in range(n):
#                 if grid[i][j] == "1":
#                     num += 1
#                     add_land(i, j)
#                     while stack:                # stack이 비면 처음 (i,j)에서 뻗어나가는 모든 섬 처리 완료
#                         x, y = stack.pop()
#                         expand_island(x, y)
#         return num


# 풀이2) 풀이1에서 "X" 표시 + stack에 넣기를 add_land로 묶음
# 시작 칸도 add_land로 stack에 넣어 while stack에서 한 번에 처리
# Time: O(m * n), Space: O(m * n) - 최악의 경우 stack
# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:
#         stack = []
#         m, n = len(grid), len(grid[0])
#
#         def in_range(x, y):
#             return 0 <= x < m and 0 <= y < n
#         num = 0
#
#         def add_land(x, y):
#             grid[x][y] = "X"
#             stack.append((x, y))
#
#         def expand_island(x, y):
#             for i in range(4):
#                 nx, ny = x + dxs[i], y + dys[i]
#                 if in_range(nx, ny) and grid[nx][ny] == "1":
#                     add_land(nx, ny)
#
#         dxs, dys = [1, 0, -1, 0], [0, 1, 0, -1]
#         for i in range(m):
#             for j in range(n):
#                 if grid[i][j] == "1":
#                     num += 1
#                     add_land(i, j)
#                     while stack:                # stack이 비면 처음 (i,j)에서 뻗어나가는 모든 섬 처리 완료
#                         x, y = stack.pop()
#                         expand_island(x, y)
#         return num


# 풀이1) stack DFS - "1"을 만나면 섬 개수 +1, 연결된 땅을 stack으로 전부 "X" 처리
# stack에 넣을 때 바로 "X"로 바꿔 재방문 x
# Time: O(m * n), Space: O(m * n) - 최악의 경우 stack
# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:
#         stack = []
#         m, n = len(grid), len(grid[0])
#
#         def in_range(x, y):
#             return 0 <= x < m and 0 <= y < n
#         num = 0
#
#         def expand_island(x, y):
#             for i in range(4):
#                 nx, ny = x + dxs[i], y + dys[i]
#                 if in_range(nx, ny) and grid[nx][ny] == "1":
#                     grid[nx][ny] = "X"
#                     stack.append((nx, ny))
#
#         dxs, dys = [1, 0, -1, 0], [0, 1, 0, -1]
#         for i in range(m):
#             for j in range(n):
#                 if grid[i][j] == "1":
#                     num += 1
#                     grid[i][j] = "X"
#                     expand_island(i, j)
#                     while stack:                # stack이 비면 처음 (i,j)에서 뻗어나가는 모든 섬 처리 완료
#                         x, y = stack.pop()
#                         expand_island(x, y)
#         return num
