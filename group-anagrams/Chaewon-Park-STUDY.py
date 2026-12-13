# 풀이1)
# 애너그램은 순서만 다르고 글자별 개수가 같음 -> 개수 리스트를 tuple로 바꿔 key로 씀 (list는 key가 안 되므로 반드시 tuple변환이 필요)
# defaultdict(list)라 처음 나온 key는 빈 리스트부터 시작
# Time: O(n * k), Space: O(n * k) - n: 단어 개수, k: 가장 긴 단어 길이
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        vocab=defaultdict(list)
        for elem in strs:
            count_letter=[0]*26
            for ch in elem:  # 리뷰 반영: 실제로 쓰는 변수라 _ 대신 ch
                count_letter[ord(ch)-ord('a')]+=1
            vocab[tuple(count_letter)].append(elem)
        return list(vocab.values())
        
