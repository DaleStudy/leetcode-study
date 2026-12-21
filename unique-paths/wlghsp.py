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


2. Bottom-up DP 구현 예정
"""
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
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
