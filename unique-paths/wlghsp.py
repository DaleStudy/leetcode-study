"""
1. Top-down DP (DFS + Memoization)

M: 행의 개수, N: 열의 개수

상태 정의:
- dp[x][y]: 현재 좌표에서 목적지까지 도달할 수 있는 경로의 개수

점화식:
- dp[x][y] = dp[x + 1][y] + dp[x][y + 1]
- 격자 범위를 벗어나는 경로는 제외

베이스 케이스:
- dp[M - 1][N - 1] = 1

TC: O(MN)
- 메모이제이션을 통해 각 상태를 한 번만 계산
- 각 상태에서 최대 두 방향 탐색

SC: O(MN)
- dp 배열: O(MN)
- 재귀 호출 스택: O(M + N)
  (목적지까지 최대 M + N - 2번 이동)


2. Bottom-up DP

상태 정의와 점화식은 Top-down과 동일

초기 조건:
- 마지막 행고 마지막 열은 목적지까지의 경로가 하나이므로 1로 초기화

계산 순서:
- 오른쪽 아래에서 왼쪽 위로 역순 순회
- 현재 상태가 의존하는 오른쪽과 아래쪽 상태를 먼저 계산

TC: O(MN)
- 마지막 행과 열 초기화: O(M + N)
- 나머지 DP 상태 계산: O(MN)

SC: O(MN)
- 2차원 dp 배열
"""
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)]
        for i in range(m):
            dp[i][n - 1] = 1
        for i in range(n):
            dp[m - 1][i] = 1
        for x in range(m - 2, -1, -1):
            for y in range(n - 2, -1, -1):
                dp[x][y] = dp[x + 1][y] + dp[x][y + 1]
        return dp[0][0]


    def uniquePaths_topdown(self, m: int, n: int) -> int:
        dp = [[-1] * n for _ in range(m)]

        def dfs(x, y):
            if x == m - 1 and y == n - 1:
                return 1
            if dp[x][y] != -1:
                return dp[x][y]

            dp[x][y] = 0

            if x + 1 < m:
                dp[x][y] += dfs(x + 1, y)
            if y + 1 < n:
                dp[x][y] += dfs(x, y + 1)

            return dp[x][y]

        return dfs(0, 0)
