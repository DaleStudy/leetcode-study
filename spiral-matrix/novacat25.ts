/*
시간 복잡도: O(n * m)
공간 복잡도: O(1)
풀이 기법: → ↓ ← ↑ 순서로 Spiral Matrix를 순회 방문한다는 점에 착안, Boundary Shrinking + Layer by Layer
원리: 
Spiral Matrix는 바깥쪽 Layer부터 네 방향으로 순회하면서 Boundary를 축소한다. 
while문은 전체 탐색 영역의 존재 여부를 확인하고, 마지막 두 방향의 if문은 앞선 Boundary 축소로 인해 순회 대상이 사라졌는지 확인한다.
이렇게 하여 따로 visited[][]를 선언하여 공간 복잡도를 낭비하지 않고 구현이 가능함.
*/
const spiralOrder = (matrix: number[][]): number[] => {
  const result: number[] = []

  const m = matrix.length
  const n = matrix[0].length

  // Boundary: 어디까지 움직일 수 있나?
  let top = 0,
    bottom = matrix.length - 1
  let left = 0,
    right = matrix[0].length - 1

  // 현재 위치는?
  let row = 0,
    col = 0

  // Direction: 어디로 움직여야 하나?
  let dir = 0
  const dr = [0, 1, 0, -1]
  const dc = [1, 0, -1, 0]

  for (let i = 0; i < m * n; i++) {
    let directionTurn = false
    const boundaries = [right, bottom, left, top]
    result.push(matrix[row][col])

    // STEP 1. 현재 방향의 Boundary에 도달했는지 확인
    switch (dir) {
      case 0:
        if (col === boundaries[0]) {
          top++
          directionTurn = true
        }
        break
      case 1:
        if (row === boundaries[1]) {
          right--
          directionTurn = true
        }
        break
      case 2:
        if (col === boundaries[2]) {
          bottom--
          directionTurn = true
        }
        break
      default:
        if (row === boundaries[3]) {
          left++
          directionTurn = true
        }
        break
    }

    // STEP 2. 도달했다면 Boundary 축소 및 방향 전환
    if (directionTurn) {
      dir = (dir + 1) % 4
    }

    // STEP 3. 다음 위치로 이동
    row += dr[dir]
    col += dc[dir]
  }

  return result
}

/*
시간 복잡도: O(m * n) m: 행의 개수, n: 열의 개수
공간 복잡도: O(m * n) m: 행의 개수, n: 열의 개수
풀이 기법: 2차원 배열을 순회하면서, 현재 위치에서 이동할 수 있는 방향을 확인하고, 이미 방문한 위치를 체크하여 방문하지 않은 위치로 이동하는 방식으로 문제를 해결함.
원리: 현재 위치에서 이동할 수 있는 방향은 오른쪽, 아래, 왼쪽, 위 순서로 진행하며, 각 방향으로 이동할 때마다 방문한 위치를 체크하여 중복 방문을 방지함. 이동할 수 없는 경우에는 방향을 바꾸어 다음 위치로 이동함.
피드백 및 주의점:
- 방문한 위치를 체크하는 visited 배열을 사용하여 중복 방문을 방지함. 또한, 이동할 수 있는 방향을 확인할 때, 배열의 경계를 벗어나지 않도록 주의해야 함.
- 공간 복잡도를 O(1)까지 줄일 수 있는 방법이 존재함. (방문한 위치를 체크하는 visited 배열을 따로 만들지 않고 구현 가능)
*/
// const spiralOrder = (matrix: number[][]): number[] => {
//   const m = matrix.length
//   const n = matrix[0].length

//   const visited: boolean[][] = Array.from({ length: m }, () =>
//     Array(n).fill(false),
//   )
//   const result: number[] = []

//   const dr = [0, 1, 0, -1]
//   const dc = [1, 0, -1, 0]

//   let dir = 0
//   let row = 0,
//     col = 0

//   for (let i = 0; i < m * n; i++) {
//     result.push(matrix[row][col])
//     visited[row][col] = true

//     let nextRow = row + dr[dir]
//     let nextCol = col + dc[dir]

//     if (
//       nextRow < 0 ||
//       nextRow >= m ||
//       nextCol < 0 ||
//       nextCol >= n ||
//       visited[nextRow][nextCol]
//     ) {
//       dir = (dir + 1) % 4
//       nextRow = row + dr[dir]
//       nextCol = col + dc[dir]
//     }

//     row = nextRow
//     col = nextCol
//   }

//   return result
// }
