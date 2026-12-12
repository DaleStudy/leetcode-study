# 2번째 풀이: 정렬& 백트래킹
# 복잡도 주석은 GPT의 도움을 받아 작성
# D = target // min(candidates) (최대 재귀 깊이), V = DFS 호출 수 (최악 O(N^D)), L = 정답 조합 길이의 합
# Time: O(N log N + V + L), Space: O(N + D)
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        answer = []
        path = []

        def dfs(start, remain):
            if remain == 0: #target에 도달
                answer.append(path[:])  # 복사본 저장
                return
            for i in range(start, len(candidates)):
                cand = candidates[i]  # 현재 path에 넣어 볼 후보 숫자
                if cand > remain:  # 정렬되어 있기 때문에 이후는 살펴볼 필요가 없음
                    break
                path.append(cand)
                dfs(i, remain - cand)  # 같은 숫자 중복 사용 가능
                path.pop()

        dfs(0, target)
        return answer


# 1번째 풀이: 2차원 DP
# dp[i][t] = 앞의 i개 숫자로 합 t를 만드는 조합 목록
# (복잡도 주석은 GPT의 도움을 받아 작성)
# K = 한 칸에 저장되는 최대 조합 수, D = 조합의 최대 길이
# Time, Space: O(m * T * K * D)
# class Solution:
#     def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
#         m = len(candidates)
#         dp = [[[] for _ in range(target + 1)] for _ in range(m + 1)]
#         for i in range(m + 1):
#             dp[i][0] = [[]]
#         for i in range(1, m + 1):
#             cand = candidates[i - 1]  # i행에서 새로 쓸 수 있게 된 숫자
#             for t in range(target + 1):
#                 dp[i][t] = dp[i-1][t][:]  # cand를 안 쓴 경우 복사
#                 if t >= cand:
#                     for comb in dp[i][t - cand]:
#                         dp[i][t].append(comb + [cand])  # cand를 하나 더 쓴 경우
#         return dp[m][target]  # 가장 마지막 행 마지막 열이 답
