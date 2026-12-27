# 풀이2) 슬라이딩 윈도우 - [left, i] 구간을 중복 없이 유지하며 i를 한 칸씩 확장
# right 대신 i로 변경
# char가 이미 나온 글자일 때
#   구간 안: left를 (중복된 글자의 마지막 위치 + 1)로 옮기기
#   구간 밖: left 그대로
# Time: O(n), Space: O(k) - k: 등장하는 글자 종류 수
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        max_length = 0
        last_index = {}         # key: 글자, value: 마지막으로 나온 위치
        m = len(s)
        for i in range(m):
            char = s[i]
            if char in last_index:
                left = max(left, last_index[char] + 1)
            last_index[char] = i        # left 계산 뒤에 갱신해야 이전 위치를 읽음
            max_length = max(max_length, i - left + 1)
        return max_length


# 풀이1) DP - dp[i] = s[i]로 끝나는, 중복 없는 가장 긴 부분 문자열 길이
# dp[i]는 아래 두 값 중 min 값을 택
#   dp[i-1]+1: i-1로 끝나는 구간에 s[i]를 이어붙인 길이
#   i - (s[i]가 마지막으로 나온 위치): 같은 글자를 포함하지 않으려면 그 다음 칸부터 시작해야 함
# 두 값 모두 "이 조건만 보면 최대 이만큼"이라는 상한이라 둘 다 만족하려면 min
# ex) "abba"의 i=3: dp[2]+1=2("ba"), 3-0=3("bba", b 중복) -> min = 2
# Time: O(n), Space: O(n) - dp
# class Solution:
#     def lengthOfLongestSubstring(self, s: str) -> int:
#         if not s:
#             return 0
#         store = {s[0]: 0}       # key: 글자, value: 마지막으로 나온 위치
#         m = len(s)
#         dp = [1 for _ in range(m)]
#         for i in range(1, m):
#             dp[i] = min(dp[i - 1] + 1, i - store.get(s[i], -1))   # 처음 나온 글자는 -1 -> i+1로 커져서 dp[i-1]+1이 선택됨
#             store[s[i]] = i     # dict의 value를 최신 위치로 갱신 (dp 계산 뒤에 해야 이전 위치를 읽음)
#         return max(dp)
