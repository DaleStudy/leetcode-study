"""
N: 입력 문자열 리스트의 원소 개수
M: 모든 원본 문자열의 길이 합
K: 인코딩된 문자열의 전체 길이

encode()
- TC: O(K)
- SC: O(K)

decode()
- TC: O(K)
- SC: O(N)
"""
class Solution:
    def encode(self, strs: List[str]) -> str:
        result = []
        for word in strs:
            result.append(f"{len(word)}#{word}")
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result = []
        n = len(s)
        i = 0
        while i < n:
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            result.append(s[j + 1: j + 1 + length])
            i = j + 1 + length
        return result
