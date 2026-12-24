/*
[2차 풀이]
시간 복잡도: O(mn): m: 행의 개수, n: 열의 개수
공간 복잡도: O(min(m,n)): m: 행의 개수, n: 열의 개수
풀이 기법: BFS(Breadth First Search)를 이용하여, 각 섬의 땅을 방문하면서, 방문한 땅을 물로 바꾸어 중복 방문을 방지하는 방식으로 문제를 해결함.
원리: 
- 2차원 배열을 순회하면서, 땅을 발견하면 BFS를 이용하여 해당 섬의 모든 땅을 방문하고, 방문한 땅을 물로 바꾸어 중복 방문을 방지함. 최종적으로 섬의 개수를 반환함.
*/
const WATER_AREA = "0"
const VISITED = "0"

const GROUND_AREA = "1"

const numIslands = (grid: string[][]): number => {
  const m = grid.length
  const n = grid[0].length
  let count = 0

  for (let i = 0; i < m; i++) {
    for (let j = 0; j < n; j++) {
      if (grid[i][j] === GROUND_AREA) {
        count++
        bfs(grid, i, j, m, n)
      }
    }
  }
  return count
}

const bfs = (
  grid: string[][],
  row: number,
  col: number,
  m: number,
  n: number,
): void => {
  const visitQueue: [number, number][] = [[row, col]]
  grid[row][col] = VISITED
  const directions = [
    [1, 0],
    [-1, 0],
    [0, 1],
    [0, -1],
  ]

  while (visitQueue.length > 0) {
    const [r, c] = visitQueue.shift()!
    for (const [dr, dc] of directions) {
      const newRow = r + dr
      const newCol = c + dc

      if (
        newRow >= 0 &&
        newRow < m &&
        newCol >= 0 &&
        newCol < n &&
        grid[newRow][newCol] === GROUND_AREA
      ) {
        grid[newRow][newCol] = VISITED
        visitQueue.push([newRow, newCol])
      }
    }
  }
}

/*
[1차 풀이]
시간 복잡도: O(m * n)
공간 복잡도: O(mn)
풀이 기법: DFS(Depth First Search)를 이용하여, 각 섬의 땅을 방문하면서, 방문한 땅을 물로 바꾸어 중복 방문을 방지하는 방식으로 문제를 해결함.
원리: 2차원 배열을 순회하면서, 땅을 발견하면 DFS를 이용하여 해당 섬의 모든 땅을 방문하고, 방문한 땅을 물로 바꾸어 중복 방문을 방지함. 최종적으로 섬의 개수를 반환함.
피드백 및 주의점:
- DFS를 이용하여 섬의 땅을 방문할 때, 방문한 땅을 물로 바꾸어 중복 방문을 방지함.
- DFS를 재귀적으로 구현하였으므로, 재귀 호출이 깊어질 경우 스택 오버플로가 발생할 수 있음. 이 경우에는 BFS(Breadth First Search)를 이용하여 구현하는 방법도 고려할 수 있음.
추가 과제:
- BFS를 이용하여 구현할 수 있는가?
- Union Find를 이용하여 구현할 수 있는가?
*/
// const WATER_AREA = "0"
// const LAND_AREA = "1"

// const numIslands = (grid: string[][]): number => {
//   let count = 0
//   const m = grid.length
//   const n = grid[0].length

//   for (let i = 0; i < m; i++) {
//     for (let j = 0; j < n; j++) {
//       if (grid[i][j] === LAND_AREA) {
//         count++
//         dfs(grid, i, j)
//       }
//     }
//   }

//   return count
// }

// const dfs = (grid: string[][], row: number, col: number) => {
//   const m = grid.length
//   const n = grid[0].length

//   if (
//     row < 0 ||
//     row >= m ||
//     col < 0 ||
//     col >= n ||
//     grid[row][col] === WATER_AREA
//   )
//     return

//   grid[row][col] = WATER_AREA

//   dfs(grid, row + 1, col)
//   dfs(grid, row - 1, col)
//   dfs(grid, row, col + 1)
//   dfs(grid, row, col - 1)
// }
