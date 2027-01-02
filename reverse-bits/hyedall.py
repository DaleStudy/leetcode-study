"""
https://leetcode.com/problems/reverse-bits/

시간 복잡도 : O(1)
공간 복잡도 : O(1)
"""

class Solution:
    def reverseBits(self, n: int) -> int:
        bits = bin(n)[2:].zfill(32)
        rev = bits[::-1]
        return int(rev, 2)
