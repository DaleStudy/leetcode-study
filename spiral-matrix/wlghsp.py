"""
M: 행의 개수
N: 열의 개수
TC: O(MN)

SC: O(1) (결과배열 제외)

결과배열 O(MN)
"""
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m, n = len(matrix), len(matrix[0])
        
        top, bottom = 0, m - 1
        left, right = 0, n - 1

        res = []
        while top <= bottom and left <= right:
            # 1. 오른쪽
            for i in range(left, right + 1):
                res.append(matrix[top][i])
            top += 1

            # 2. 아래쪽
            for i in range(top, bottom + 1):
                res.append(matrix[i][right])
            right -= 1

            # 3. 왼쪽
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    res.append(matrix[bottom][i])
                bottom -= 1

            # 4. 위쪽
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    res.append(matrix[i][left])
                left += 1
            

        return res
