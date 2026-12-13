# 풀이2) 문자열은 immutable이라 +=는 이론상 매번 새 문자열로 복사됨 -> 리스트에 모았다가 마지막에 join으로 한 번에 합치기
# Time: O(n), Space: O(n) - n: 모든 문자열 길이의 합

class Solution:

    def encode(self, strs: List[str]) -> str:
        letter=[]
        for elem in strs:
            letter.append(str(len(elem))+"/"+elem+"/")
        return "".join(letter) #수정!

    def decode(self, s: str) -> List[str]:
        answer=[]
        i=0   # 길이 숫자 시작 위치
        j=0   # '/' 찾으며 이동
        while j<len(s):
            if s[j]=="/":
                length=int(s[i:j])
                answer.append(s[j+1:j+1+length])
                i=j+1+length+1    #마지막 +1을 한 이유는 가독성으로 붙인 '/' 건너뛰기 위함
                j=i              
            else:
                j+=1
        return answer


# 풀이1) 길이 + '/' + 내용 + '/' 형식으로 이어 붙이기
# 문자열을 어떻게 구분할 수 있을까?==> 각 문자열의 길이를 알면 길이 단위로 자르기
# 문자열 안에 어떤 글자가 와도 되도록 내용은 '/'가 아니라 길이로 자름
# 앞의 '/'는 길이 숫자가 끝나는 위치 표시, 뒤의 '/'는 가독성용이라 decode에서 건너뜀
# 예: ["hi", "a/b"] -> "2/hi/3/a/b/"
# Time: O(n), Space: O(n) - n: 모든 문자열 길이의 합 
# class Solution:

#     def encode(self, strs: List[str]) -> str:
#         letter=''
#         for elem in strs:
#             letter+=str(len(elem))
#             letter+="/"
#             letter+=elem
#             letter+="/"
#         return letter

#     def decode(self, s: str) -> List[str]:
#         answer=[]
#         i=0   # 길이 숫자 시작 위치
#         j=0   # '/' 찾으며 이동
#         while j<len(s):
#             if s[j]=="/":
#                 length=int(s[i:j])
#                 answer.append(s[j+1:j+1+length])
#                 i=j+1+length+1    #마지막 +1을 한 이유는 가독성으로 붙인 '/' 건너뛰기 위함
#                 j=i              
#             else:
#                 j+=1
#         return answer
