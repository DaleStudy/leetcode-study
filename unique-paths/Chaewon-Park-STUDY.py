# 풀이2) 2차원 배열에서 1차원 배열로 줄여 공간복잡도 감소
# 매 행마다 새로운 path배열로 갱신
# path[j]는 윗줄 값, path[j-1]은 이번 줄에서 방금 갱신한 왼쪽 값

# Time: O(m * n), Space: O(n)

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        path = [1] * n
        for i in range(1, m):
            for j in range(1, n):
                path[j] = path[j - 1] + path[j]
        return path[n - 1]


# 풀이1) DP - path[i][j] = (0,0)에서 (i,j)까지 가는 경로 수
# 오른쪽, 아래로만 이동하므로 (i,j)에는 위 (i-1,j) 또는 왼쪽 (i,j-1)칸에 도달하는 경로 수의 합
# m,n=1,1 일 경우는 경우의 수 1가지
# Time: O(m * n), Space: O(m * n)
# class Solution:
#     def uniquePaths(self, m: int, n: int) -> int:
#         path = [[1] * n for _ in range(m)]
#         for i in range(1, m):
#             for j in range(1, n):
#                 path[i][j] = path[i - 1][j] + path[i][j - 1]
#         return path[m - 1][n - 1]

