# 풀이2) 가운데에서 넓히기
# palindrome은 가운데를 기준으로 대칭 -> center를 정해 놓고 양 끝 글자가 같은 동안 바깥으로 넓히며 개수 세기
# 가운데가 글자 하나(palindrome 길이가 홀수)일 때와 글자 사이(palindrome 길이가 짝수)일 때를 모든 center에서 둘 다 확인
# Time: O(n^2), Space: O(1)
class Solution:
    def countSubstrings(self, s: str) -> int:
        num = 0

        def expand(left, right):
            nonlocal num
            while left >= 0 and right < len(s) and s[left] == s[right]:
                num += 1
                left -= 1
                right += 1

        for center in range(len(s)):
            expand(center, center)        # 홀수 길이: 가운데가 글자 하나
            expand(center, center + 1)    # 짝수 길이: 가운데가 글자 사이
        return num


# 풀이1) 모든 부분 문자열 확인
# i: 부분 문자열의 첫 글자 위치, j: 마지막 글자 위치 -> j = i일 때가 한 글자 자기 자신
# s[i:j + 1]을 잘라서 뒤집은 것([::-1])과 같으면 palindrome
# Time: O(n^3), Space: O(n)
# class Solution:
#     def countSubstrings(self, s: str) -> int:
#         num = 0
#         for i in range(len(s)):
#             for j in range(i, len(s)):
#                 substring = s[i:j + 1]
#                 if substring == substring[::-1]:
#                     num += 1
#         return num

#      *        .       *          .        *
#   .     ___ __ ___ ____     *         .
#        |_  )  \_  )__  |        .
#    *    / / () / /  / /    .          *
#        /___\__/___|/_/          *
#   .         *          .     *         .
#
#                 __  _
#             .-.'  `; `-._
#            (_,         .-:
#          ,'o"(           )
#         (__,-'            )>
#            (              )
#             `-'._.--._.-'
#                |||  |||
#
#        ~ 새해 복 많이 받으세요 ~
#
#   *   .   *   .   *   .   *   .   *   .   *
