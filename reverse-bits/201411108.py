# TC: O(1)
# SC: O(1)
# 풀이:
# - 1. xor masking 방식으로 0과 1을 바꾸는 방식을 선택. 문제의 조건은 32비트에서 숫자를 바꾸는 것이기 때문에 잘못된 접근 방법
# - 2. shift 연산과 &, | 를 사용해서 이진수를 하나씩 옮기는 방식 사용
class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0

        for i in range(32):
            result |= ((n >> i) & 1) << (31 - i)
        
        return result


