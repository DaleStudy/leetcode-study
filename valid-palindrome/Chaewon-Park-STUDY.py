# 3번째 풀이: 2번째 풀이와 같은 투 포인터 방식, 단 공간복잡도 줄임
# 문자열 전체를 lower()로 바꾸지 않고, 비교할 때마다 한 글자씩 lower()해서 공간 복잡도를 O(1)로 줄임
class Solution:
    # Time: O(n), Space: O(1)
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True


# 2번째 풀이: 투 포인터
# class Solution:
#     # Time: O(n), Space: O(n)
#     def isPalindrome(self, s: str) -> bool:
#         s=s.lower()
#         left,right=0,len(s)-1
#         while left<right:
#             if not s[left].isalnum():
#                 left+=1
#                 continue
#             if not s[right].isalnum():
#                 right-=1
#                 continue
#             if s[left]!=s[right]:
#                 return False
#             left+=1
#             right-=1
#         return True


# 1번째 풀이
# class Solution:
#     # Time: O(n)( for loop 순회 및 reverse) Space: O(n)
#     def isPalindrome(self, s: str) -> bool:
#         s=s.lower()
#         arrange=''
#         for elem in s:
#             if elem.isalnum(): #처음에 isalpha()로 시도했다가 숫자도 포함해야해서 isalnum()으로 교체
#                 arrange+=elem
#         return arrange==arrange[::-1]
