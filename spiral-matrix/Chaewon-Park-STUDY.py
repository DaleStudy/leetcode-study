# 풀이2) 풀이1 구조를 따라가되 visited를 없애는 풀이
# 경계 지점에 돌아가서 방향 전환을 해야할 때 경계 제외해서 in_range가 지나간 줄을 범위 밖으로 봄
# Time: O(m * n), Space: O(1) - result 제외
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        dxs, dys = [0, 1, 0, -1], [1, 0, -1, 0]
        x, y = 0, 0
        result = []
        d = 0
        m, n = len(matrix), len(matrix[0])
        top, bottom, left, right = 0, m, 0, n
        def in_range(x, y):
            return top <= x < bottom and left <= y < right
        while len(result) < m * n:
            result.append(matrix[x][y])
            nx, ny = x + dxs[d], y + dys[d]
            if in_range(nx, ny):
                x, y = nx, ny
            else:
                if d == 0: #오른쪽 방향으로 가니 윗 행 제거 
                    top += 1
                elif d == 1:
                    right -= 1
                elif d == 2:
                    bottom -= 1
                else:
                    left += 1
                d = (d + 1) % 4
                x, y = x + dxs[d], y + dys[d]
        return result








# 풀이1) 방향 배열(오른쪽→아래→왼쪽→위)로 이동하다가 범위 밖이거나 이미 방문한 칸이면 시계 방향으로 회전
# Time: O(m * n), Space: O(m * n) - visited
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        dxs,dys=[0,1,0,-1],[1,0,-1,0]
        x,y=0,0
        result=[]
        direction=0                      
        m,n=len(matrix),len(matrix[0])
        def in_range(x,y):
            return 0<=x<m and 0<=y<n
        visited=set()
        while len(result)<m*n:     
            result.append(matrix[x][y])
            visited.add((x,y))
            nx,ny=x+dxs[direction],y+dys[direction]
            if in_range(nx,ny) and (nx,ny) not in visited:
                x,y=nx,ny
            else:
                direction=(direction+1)%4           # 시계방향 회전
                x,y=x+dxs[direction],y+dys[direction]
        return result
