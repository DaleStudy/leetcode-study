/* 
[3차 풀이]
시간 복잡도: O(mn)
공간 복잡도: O(1)
풀이 방법: In-place Markers
원리:
- (0,0)일 때와 첫 번째 열인 경우를 특수한 상황(isFirstCol: boolean)으로 두고, 그 플래그가 충족되면 해당 행/열을 일괄적으로 0으로 바꿀 수 있음.
- [핵심 원리] (i,j) 좌표값이 0인 경우에는 해당 행/열의 첫 좌표 => (i,0), (0,j) 전부 0임이 분명하므로 순회 도중 0으로 표시함.
- 위에서 Edge Case일 때에는 이미 알아서 처리를 하고 있으므로 for문을 통한 반복문은 (1,1)부터 시작함.
  - [핵심 원리]에 의해, 순회를 돌고 있는 (i,j)의 좌표 중 첫 행/열이 0이면 그 좌표 역시 0으로 마킹함.
*/

const setZeroes = (matrix: number[][]): void => {
  const m = matrix.length,
    n = matrix[0].length
  let isFirstCol = false

  // 우선은 O(m x n)으로 전체 배열을 순회를 돌며, firstCol 여부를 판정하고, (i,j) 기준으로 (i,0), (0,j) 좌표를 0으로 초기화시켜줌.
  for (let i = 0; i < m; i++) {
    if (matrix[i][0] === 0) isFirstCol = true
    for (let j = 1; j < n; j++) {
      if (matrix[i][j] === 0) {
        matrix[i][0] = 0
        matrix[0][j] = 0
      }
    }
  }

  // 첫 번째 열 or (0,0)일 경우에는 아래에서 제어하므로 (1,1)부터 순회를 돌림. (i,0) 혹은 (0,j)의 좌표가 0이면 순회를 돌고 있는 (i,j) 좌표도 0으로 뒤집어씌움.
  for (let i = 1; i < m; i++) {
    for (let j = 1; j < n; j++) {
      if (matrix[i][0] === 0 || matrix[0][j] === 0) {
        matrix[i][j] = 0
      }
    }
  }

  // (0,0) 좌표가 0일 경우 (0,j) 좌표를 전부 0으로 초기화함. 해당하지 않는 경우에는 패스.
  if (matrix[0][0] === 0) {
    for (let j = 0; j < n; j++) {
      matrix[0][j] = 0
    }
  }

  // 첫 열에 해당할 경우, [i][0]에 해당하는 값을 전부 0으로 초기화함. 해당하지 않는 경우에는 패스.
  if (isFirstCol) {
    for (let i = 0; i < m; i++) {
      matrix[i][0] = 0
    }
  }
}

/*
[2차 풀이]
시간 복잡도: O(mn): m: 행의 개수, n: 열의 개수
공간 복잡도: O(mn)
풀이 기법: 1차 풀이와 원리는 크게 다르지 않으나, Set을 이용해 중복을 방지하고 각 행과 열을 0으로 만드는 방식으로 문제를 해결함.
추가 과제: In-Place Markers 원리를 응용하여 공간 복잡도를 크게 줄일 수 있는가?
*/
// const setZeroes = (matrix: number[][]): void => {
//   const m = matrix.length,
//     n = matrix[0].length
//   const zeroRow = new Set<number>(),
//     zeroCol = new Set<number>()

//   for (let i = 0; i < m; i++) {
//     for (let j = 0; j < n; j++) {
//       if (matrix[i][j] === 0) {
//         zeroRow.add(i)
//         zeroCol.add(j)
//       }
//     }
//   }

//   for (let i = 0; i < m; i++) {
//     for (let j = 0; j < n; j++) {
//       if (zeroRow.has(i) || zeroCol.has(j)) {
//         matrix[i][j] = 0
//       }
//     }
//   }
// }

/*
[1차 풀이]
시간 복잡도: O(mn+k(m+n)) m: 행의 개수, n: 열의 개수, k: 0의 개수
공간 복잡도: O(m × n) (최악의 경우)
풀이 방법: 2차원 배열을 순회하면서, 0이 있는 위치를 기록하고, 기록된 위치를 기준으로 해당 행과 열을 0으로 만드는 방식으로 문제를 해결함.
원리: 2차원 배열을 순회하면서, 0이 있는 위치를 기록하고, 기록된 위치를 기준으로 해당 행과 열을 0으로 만드는 방식으로 문제를 해결함. 이때, 0이 있는 위치를 기록하는 배열을 따로 만들어서, 중복된 위치를 처리하지 않도록 함.
피드백 및 주의점:
- 0이 있는 위치를 기록하는 배열을 따로 만들어서, 중복된 위치를 처리하지 않도록 함.
- 현재 구현 방법은 일반적인 Brute Force 방식(Copy of Matrix)으로 구현되어 있으며, 시간/공간 복잡도 양면에서 개선의 여지가 많음.
- 시간 복잡도를 O(mn)으로 줄일 수 있는 방법이 존재함. 
- 공간 복잡도를 O(1)까지 줄일 수 있는 방법이 존재함. 
추가 과제:
- 0이 있는 위치를 기록하는 배열을 따로 만들지 않고 구현할 수 있는가?
- 0이 있는 위치를 기록하는 배열을 따로 만들지 않고 구현할 수 있다면, 시간 복잡도를 O(mn)으로 줄일 수 있는가?
*/
// const setZeroes = (matrix: number[][]): void => {
//   const m = matrix.length
//   const n = matrix[0].length

//   const xIdxList: number[] = []
//   const yIdxList: number[] = []

//   for (let i = 0; i < m; i++) {
//     for (let j = 0; j < n; j++) {
//       if (matrix[i][j] === 0) {
//         yIdxList.push(i)
//         xIdxList.push(j)
//       }
//     }
//   }

//   const idxListLen = xIdxList.length

//   for (let i = 0; i < idxListLen; i++) {
//     const currentX = xIdxList[i]
//     const currentY = yIdxList[i]

//     for (let y = 0; y < m; y++) {
//       matrix[y][currentX] = 0
//     }

//     for (let x = 0; x < n; x++) {
//       matrix[currentY][x] = 0
//     }
//   }
// }
