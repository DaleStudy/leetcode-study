"""
1. SC: O(M  + N) 풀이
TC: O(MN) - 행렬을 두번 순회
SC: O(M + N) - 최대 M개의 행 번호와 N개의 열 번호 저장

2. SC: O(1) 풀이
TC: O(MN) - 행렬을 두 번 순회하고 첫 번째 행과 열을 별도로 처리 
SC: O(1) - 첫 번째 행과 열을 마커로 재사용하고 두 개의 boolean 변수만 사용

핵심 아이디어: 
- matrix[i][0]: i번째 행을 0으로 변경할지 기록
- matrix[0][j]: j번째 열을 0으로 변경할지 기록
- 첫 번째 행과 열의 기존 0 존재 여부는 별도로 저장
- 마커 정보가 훼손되지 않도록 첫 번째 행과 열은 마지막에 처리
"""
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
         # SC: O(1) 풀이
        m, n = len(matrix), len(matrix[0])
        first_row_zero = any(matrix[0][i] == 0 for i in range(n))
        first_col_zero = any(matrix[i][0] == 0 for i in range(m))

        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        if first_row_zero:
            for i in range(n):
                matrix[0][i] = 0
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0

    def setZeroes_o_m_n(self, matrix: list[list[int]]) -> None:
        # SC: O(M  + N) 풀이
        m, n = len(matrix), len(matrix[0])

        zero_rows = [False] * m
        zero_cols = [False] * n
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    zero_rows[i] = True
                    zero_cols[j] = True

        for i in range(m):
            for j in range(n):
                if zero_rows[i] or zero_cols[j]:
                    matrix[i][j] = 0
