"""
Sliding Window + Hash Set
N: 문자열의 길이
K: 가능한 문자열의 종류

윈도우 정의:
- s[left:right] (right는 포함되지 않음)
- 윈도우 내에는 중복 문자가 존재하지 않음 
- alphas는 현재 윈도우에 포함된 문자들의 집합

탐색 과정:
- 새로운 문자라면 right 를 이동하여 윈도우 확장
- 중복 문자라면 left를 이동하여 윈도우 축소
- 매 반복마다 최대 윈도우 길이 갱신

TC: O(N)
-  left와 right는 각각 최대 N번 이동
- Hash Set의 조회, 삽입, 삭제는 평균 O(1)

SC: O(min(N, K))
- Hash Set에는 최대 min(N, K)개의 문자 저장
- 문자 종류가 제한되어 있으므로 O(1)
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        alphas = set()
        max_length = 0
        left, right = 0, 0

        while right < n:
            if s[right] not in alphas:
                alphas.add(s[right])
                right += 1
            else:
                alphas.discard(s[left])
                left += 1
                
            max_length = max(max_length, right - left)
            
        return max_length
