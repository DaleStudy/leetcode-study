"""
1. UnionFind 풀이
M: 행의 개수, N: 열의 개수
ɑ: 아커만 역함수

TC: O(MN)
- 전체 격자를 순회하며 각 육지에서 최대 2번의 union 수행
- 경로 압축과 Union by Size로 연산당 분할 상환 O(ɑ(MN))
- 실질적으로 O(MN)에 가까움

SC: O(MN)
- parent와 size 배열

2. DFS 풀이
TC: O(MN)
- 각 격자를 최대 한 번씩 방문
- 방문한 육지에서 인접한 4방향 탐색

SC: O(MN)
- 최악의 경우 모든 육지가 연결되어 재귀 호출 스택이 O(MN)
- 원본 grid를 수정하므로 별도의 visited 배열은 사용하지 않음
"""

class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self._count = 0

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> None:
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return
        
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self._count -= 1

    def increment_count(self) -> None:
        self._count += 1

    def get_count(self) -> int:
        return self._count

class Solution:
    def numIslands_unionFind(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        uf = UnionFind(m * n)

        for i in range(m):
            for j in range(n):
                if grid[i][j] != '1': continue

                uf.increment_count()

                for dx, dy in [(-1, 0), (0, -1)]:
                    nx, ny = i + dx, j + dy
                    if not (0 <= nx < m and 0 <= ny < n): continue
                    if grid[nx][ny] != '1': continue

                    uf.union(i * n + j, nx * n + ny)

        return uf.get_count()

    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(x, y):
            grid[x][y] = '#'

            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < m and 0 <= ny < n): continue
                if grid[nx][ny] != '1': continue

                dfs(nx, ny)

        m, n = len(grid), len(grid[0])
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1': 
                    count += 1
                    dfs(i, j)

        return count
