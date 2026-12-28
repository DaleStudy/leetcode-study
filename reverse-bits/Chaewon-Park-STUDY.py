# 풀이2) 숫자 기준 - 문자열 없이 result를 숫자로 직접 만듦
# n % 2(나머지)가 n의 마지막 bit, n //= 2로 그 bit를 버림
# 매 반복마다 result에 2를 곱해 왼쪽으로 한 칸 밀고 꺼낸 bit를 붙임
# 먼저 붙인 bit일수록 2가 많이 곱해져 맨 왼쪽 자리로 감 -> reverse
# Time: O(1), Space: O(1)
class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for _ in range(32):
            result = result * 2 + (n % 2)
            n = n // 2
        return result


# 풀이1) 문자열 기준 - dfs로 n을 2로 나눈 나머지를 순서대로 붙여 뒤집힌 binary 문자열을 만들고,
# 32자리까지 0으로 채운 뒤 int(binary, 2)로 십진수 변환
# Time: O(1), Space: O(1)
# class Solution:
#     def reverseBits(self, n: int) -> int:
#         binary = ''
#
#         def dfs(n):
#             nonlocal binary
#             binary += str(n % 2)
#             if n < 2:
#                 return
#             dfs(n // 2)
#         dfs(n)
#         binary += "0" * (32 - len(binary))  # reverse binary
#         return int(binary, 2)
