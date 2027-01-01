# 풀이1) 2차원 DP
# m: text1의 길이, n: text2의 길이
# dp[i][j] = text1의 앞 i글자와 text2의 앞 j글자의 LCS 길이 (0번 행, 0번 열은 빈 문자열이라 0)
# text1[i - 1]과 text2[j - 1]을 비교해서
#   같으면: 대각선 dp[i - 1][j - 1] + 1
#     -> 두 글자를 한 쌍으로 LCS에 썼으니, 양쪽에서 한 글자씩 뺀 문제의 답에 1을 더함
#        (위나 왼쪽 칸은 한쪽 글자가 남아 있어 같은 글자를 두 번 세게 될 수 있음)
#   다르면: max(왼쪽 dp[i][j - 1], 위 dp[i - 1][j])
#     -> 둘 중 하나는 LCS에 못 쓰니까, text2에서 한 글자 뺀 경우와 text1에서 한 글자 뺀 경우 중 더 긴 쪽
# Time: O(m * n), Space: O(m * n)
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i][j - 1], dp[i - 1][j])
        return dp[m][n]
        
