# TC: O(1)
# SC: O(1)
# 풀이:
# - 1. xor masking 방식으로 0과 1을 바꾸는 방식을 선택. 문제의 조건은 32비트에서 숫자를 바꾸는 것이기 때문에 잘못된 접근 방법
# - 2. bit 연산자를 사용해서 푸는 방식으로 변경.
#      n에서 i번째 자리를 오른쪽으로 옮겨서 & 1을 통해서 i번째 숫자 추출
#      추출한 숫자를 31 - i 만큼 왼쪽으로 옮겨서 자리 변경
#      누적 결과를 |를 사용하여 합치기
class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0

        for i in range(32):
            result |= ((n >> i) & 1) << (31 - i)
        
        return result


