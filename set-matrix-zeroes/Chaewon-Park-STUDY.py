# 풀이2) 0이 있는 행/ 열 번호를 set에 모아 두고, 두 번째 loop에서 set에 있는 좌표의 같은 행 열에 있는 칸을 0으로
# Time: O(m * n), Space: O(m + n)
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m,n=len(matrix),len(matrix[0])

        rows,cols=set(),set()
        for i in range(m):
            for j in range(n):
                if matrix[i][j]==0:
                    rows.add(i)
                    cols.add(j)
        for i in range(m):
            for j in range(n):
                if i in rows or j in cols:
                    matrix[i][j]=0


# 풀이1) 0을 만나면 행·열의 0이 아닌 칸을 "#"로 표시, 마지막에 0으로 변환
# Time: O(m * n * (m + n)), Space: O(1)
# class Solution:
#     def setZeroes(self, matrix: list[list[int]]) -> None:
#         m,n=len(matrix),len(matrix[0])
#
#         for i in range(m):
#             for j in range(n):
#                 if matrix[i][j]==0:
#                     for k in range(n):
#                         if matrix[i][k]!=0:
#                             matrix[i][k]="#"
#                     for r in range(m):
#                         if matrix[r][j]!=0:
#                             matrix[r][j]="#"
#
#         for i in range(m):
#             for j in range(n):
#                 if matrix[i][j]=="#":
#                     matrix[i][j]=0
