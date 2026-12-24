/*
[2차 풀이]
시간 복잡도: O(mn): m: 행의 개수, n: 열의 개수
공간 복잡도: O(mn)
풀이 기법: 1차 풀이와 원리는 크게 다르지 않으나, Set을 이용해 중복을 방지하고 각 행과 열을 0으로 만드는 방식으로 문제를 해결함.
추가 과제: In-Place Markers 원리를 응용하여 공간 복잡도를 크게 줄일 수 있는가?
*/
const setZeroes = (matrix: number[][]): void => {
  const m = matrix.length,
    n = matrix[0].length
  const zeroRow = new Set<number>(),
    zeroCol = new Set<number>()

  for (let i = 0; i < m; i++) {
    for (let j = 0; j < n; j++) {
      if (matrix[i][j] === 0) {
        zeroRow.add(i)
        zeroCol.add(j)
      }
    }
  }

  for (let i = 0; i < m; i++) {
    for (let j = 0; j < n; j++) {
      if (zeroRow.has(i) || zeroCol.has(j)) {
        matrix[i][j] = 0
      }
    }
  }
}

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
