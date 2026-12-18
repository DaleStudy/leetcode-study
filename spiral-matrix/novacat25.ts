/*
시간 복잡도: O(m * n) m: 행의 개수, n: 열의 개수
공간 복잡도: O(m * n) m: 행의 개수, n: 열의 개수
풀이 기법: 2차원 배열을 순회하면서, 현재 위치에서 이동할 수 있는 방향을 확인하고, 이미 방문한 위치를 체크하여 방문하지 않은 위치로 이동하는 방식으로 문제를 해결함.
원리: 현재 위치에서 이동할 수 있는 방향은 오른쪽, 아래, 왼쪽, 위 순서로 진행하며, 각 방향으로 이동할 때마다 방문한 위치를 체크하여 중복 방문을 방지함. 이동할 수 없는 경우에는 방향을 바꾸어 다음 위치로 이동함.
피드백 및 주의점:
- 방문한 위치를 체크하는 visited 배열을 사용하여 중복 방문을 방지함. 또한, 이동할 수 있는 방향을 확인할 때, 배열의 경계를 벗어나지 않도록 주의해야 함.
- 공간 복잡도를 O(1)까지 줄일 수 있는 방법이 존재함. (방문한 위치를 체크하는 visited 배열을 따로 만들지 않고 구현 가능)
*/
const spiralOrder = (matrix: number[][]): number[] => {
  const m = matrix.length
  const n = matrix[0].length

  const visited: boolean[][] = Array.from({ length: m }, () =>
    Array(n).fill(false),
  )
  const result: number[] = []

  const dr = [0, 1, 0, -1]
  const dc = [1, 0, -1, 0]

  let dir = 0
  let row = 0,
    col = 0

  for (let i = 0; i < m * n; i++) {
    result.push(matrix[row][col])
    visited[row][col] = true

    let nextRow = row + dr[dir]
    let nextCol = col + dc[dir]

    if (
      nextRow < 0 ||
      nextRow >= m ||
      nextCol < 0 ||
      nextCol >= n ||
      visited[nextRow][nextCol]
    ) {
      dir = (dir + 1) % 4
      nextRow = row + dr[dir]
      nextCol = col + dc[dir]
    }

    row = nextRow
    col = nextCol
  }

  return result
}
