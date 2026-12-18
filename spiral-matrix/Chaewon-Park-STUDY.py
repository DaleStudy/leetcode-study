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
