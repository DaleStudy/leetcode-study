# 풀이1) 슬라이딩 윈도우 + 알파벳 26칸 count 배열
# count_num: 창문 [left, i] 안의 글자별 개수 (i로 들어오면 +1, left로 나가면 -1)
# 창문 길이 - max(count_num) = 가장 많이 나온 글자로 문자열을 연결할 때  바꿔야 하는 글자 수
#   k 이하: 가능한 창문 -> 길이로 max_length 갱신
#   k 초과: left를 한 칸씩 줄이며 다시 k 이하로 
# Time: O(26 * n) = O(n) - max(count_num)이 매번 26칸 확인, Space: O(1) - 26칸 고정
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, max_length = 0, 0
        count_num = [0] * 26
        m = len(s)
        for i in range(m):
            count_num[ord(s[i]) - ord("A")] += 1
            while (i - left + 1) - max(count_num) > k:  # 교체 글자 수가 k보다 크다면
                count_num[ord(s[left]) - ord("A")] -= 1
                left += 1
            max_length = max(max_length, i - left + 1)
        return max_length
        
