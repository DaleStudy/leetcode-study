"""
https://leetcode.com/problems/longest-repeating-character-replacement/

시간 복잡도 : 
공간 복잡도 : 
"""

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left, answer = 0, 0

        for right in range(len(s)):
            # 1. 오른쪽 문자를 구간에 추가 
            char = s[right]
            count[char] = count.get(char, 0) + 1

            # 2. 교체 횟수가 k를 넘으면 왼쪽을 줄이기, 안넘으면 pass
            while (right - left + 1) - max(count.values()) > k:
                count[s[left]] -= 1
                left += 1
            
            # 3. 가능한 구간의 최대 길이 기록
            answer = max(answer, right - left + 1)
        
        return answer 
