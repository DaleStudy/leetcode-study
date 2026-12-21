"""
1. SC: O(M  + N) 풀이
TC: O(MN) - 행렬을 두번 순회
SC: O(M + N) - 최대 M개의 행 번호와 N개의 열 번호 저장

2. SC: O(1)으로 최적화 가능하다고 하니 도전 예정...
"""
class Solution:
    def setZeroes_o_m_n(self, matrix: list[list[int]]) -> None:
        # SC: O(M  + N) 풀이
        zero_rows = set()
        zero_cols = set()
        
        m, n = len(matrix), len(matrix[0])
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    zero_rows.add(i)
                    zero_cols.add(j)

        for i in range(m):
            for j in range(n):
                if i in zero_rows or j in zero_cols:
                    matrix[i][j] = 0
