# TC: O(n), 최대 n만큼 반복
# SC: O(1), moment 변수에 값을 쌓아서 저장
# 풀이:
# - 1. sliding window 방식으로, 문자열에 문자가 이미 있는 경우에는 그 이전 문자까지 버리고 갱신
from collections import defaultdict

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window
        moment = ''
        max_len = 0
        
        for i in range(len(s)):
            if s[i] in moment:
              # 앞에 있는 친구를 드랍
              existed_character = moment.index(s[i])
              moment = moment[existed_character + 1:]
              moment += s[i]
            else:
              moment += s[i]
            
            max_len = max(max_len, len(moment))

        return max_len

