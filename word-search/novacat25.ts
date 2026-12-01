/*
[부록]
시간 복잡도: O(m * n * 3^l) - m: board의 행, n: board의 열, l: word의 길이
공간 복잡도: O(l) - l: word의 길이
풀이 기법: 기존의 Character Matching + Backtracking 풀이에서, wordCount Record를 응용해 더 희소한 Character부터 탐색하도록 개선함. (Pruning)
풀이 원리: 
(1) board의 모든 좌표를 순회하며, dfs 탐색을 시작한다.
(2) dfs 탐색 중, 현재 좌표는 #로 임시로 기록한다. 이는 현재 좌표를 방문한 상태로 표시하기 위함이며, Sentinel Value로 활용되므로 Boundary Check 시에 board[i][j] !== word[idx] 조건을 만족하지 않게 된다.
(3) idx 값이 word.length와 같아지는 경우에는 탐색하지 않고 바로 true로 반환한다. 이는 path의 길이가 word의 길이와 같아졌음을 의미하며, word와 path가 일치함을 보장한다.(배열 idx는 0부터 시작하므로, index + 1이 word.length와 같아지는 경우에는 path의 길이가 word의 길이와 같아진다.)
*/
// const START_INDEX = 0
// const VISITED_POSITION = "#"

// const reverseWord = (str: string) => str.split("").reverse().join("")
// const getWordCount = (countRecord: Record<string, number>, alphabet: string) =>
//   countRecord[alphabet] || 0

// const exist = (board: string[][], word: string): boolean => {
//   const h = board.length
//   const w = board[0].length

//   const boardCount: Record<string, number> = {}
//   for (let i = 0; i < h; i++) {
//     for (let j = 0; j < w; j++) {
//       boardCount[board[i][j]] = (boardCount[board[i][j]] || 0) + 1
//     }
//   }

//   const wordCount: Record<string, number> = {}
//   for (const alphabet of word) {
//     wordCount[alphabet] = (wordCount[alphabet] || 0) + 1
//     // 비싼 탐색 수행 전 저렴한 연산으로 불가능한 경우를 제거함.
//     if (wordCount[alphabet] > (boardCount[alphabet] || 0)) {
//       return false
//     }
//   }

//   let searchWord = word
//   const initialWord = word[0]
//   const lastWord = word[word.length - 1]
//   if (
//     getWordCount(boardCount, initialWord) > getWordCount(boardCount, lastWord)
//   ) {
//     searchWord = reverseWord(word)
//   }

//   const backtrack = (i: number, j: number, idx: number): boolean => {
//     if (idx === searchWord.length) {
//       return true
//     }

//     //Boundary Check
//     if (i < 0 || i >= h || j < 0 || j >= w || board[i][j] !== searchWord[idx]) {
//       return false
//     }

//     const temp = board[i][j]
//     board[i][j] = VISITED_POSITION

//     const found =
//       backtrack(i + 1, j, idx + 1) ||
//       backtrack(i - 1, j, idx + 1) ||
//       backtrack(i, j + 1, idx + 1) ||
//       backtrack(i, j - 1, idx + 1)

//     board[i][j] = temp

//     return found
//   }

//   for (let i = 0; i < h; i++) {
//     for (let j = 0; j < w; j++) {
//       if (backtrack(i, j, START_INDEX)) {
//         return true
//       }
//     }
//   }

//   return false
// }

/*
[2차 풀이]
시간 복잡도: O(m * n * 3^l) - m: board의 행, n: board의 열, l: word의 길이
공간 복잡도: O(l) - l: word의 길이
풀이 기법: Character Matching + Backtracking. DFS 탐색 중, 현재 좌표의 board[i][j]가 word[idx]와 다르면 더 이상 탐색하지 않고 return한다. 또한, 현재 좌표를 방문한 상태로 표시하여, 상하좌우로 이동하며 dfs 탐색을 이어간다. dfs 탐색이 끝나면, 현재 좌표를 방문하지 않은 상태로 되돌린다. (Backtracking)
풀이 원리: 
(1) board의 모든 좌표를 순회하며, dfs 탐색을 시작한다.
(2) dfs 탐색 중, 현재 좌표는 #로 임시로 기록한다. 이는 현재 좌표를 방문한 상태로 표시하기 위함이며, Sentinel Value로 활용되므로 Boundary Check 시에 board[i][j] !== word[idx] 조건을 만족하지 않게 된다.
(3) idx 값이 word.length와 같아지는 경우에는 탐색하지 않고 바로 true로 반환한다. 이는 path의 길이가 word의 길이와 같아졌음을 의미하며, word와 path가 일치함을 보장한다.(배열 idx는 0부터 시작하므로, index + 1이 word.length와 같아지는 경우에는 path의 길이가 word의 길이와 같아진다.)
*/
const START_INDEX = 0
const VISITED_POSITION = "#"

const exist = (board: string[][], word: string): boolean => {
  const h = board.length
  const w = board[0].length

  const backtrack = (i: number, j: number, idx: number): boolean => {
    // 이번 로직의 아이디어: 성공적으로 방문하여 idx 길이가 word.length와 충족 시에 true를 반환하도록 함.
    if (idx === word.length) {
      return true
    }

    //Boundary Check
    if (i < 0 || i >= h || j < 0 || j >= w || board[i][j] !== word[idx]) {
      return false
    }

    // 방문한 값은 Sentinel Value인 #(혹은 . 등의 임의의 값)으로 꽂아두어 기존의 true/false 역할을 대신함.
    const temp = board[i][j]
    board[i][j] = VISITED_POSITION

    // 수평 및 수직으로 일괄 탐색. Call Stack에 의해 순차적으로 실행됨.
    const found =
      backtrack(i + 1, j, idx + 1) ||
      backtrack(i - 1, j, idx + 1) ||
      backtrack(i, j + 1, idx + 1) ||
      backtrack(i, j - 1, idx + 1)

    // Backtracking 적용
    board[i][j] = temp

    return found
  }

  for (let i = 0; i < h; i++) {
    for (let j = 0; j < w; j++) {
      if (backtrack(i, j, START_INDEX)) {
        return true
      }
    }
  }
  return false
}

/*
[1차 풀이]
시간 복잡도: O(m * n * 4^l) - m: board의 행, n: board의 열, l: word의 길이
공간 복잡도: O(l) - l: word의 길이
풀이 기법: DFS + Backtracking. Pruning을 따로 활용하지 않았으나, DFS 탐색 중 word의 길이와 path의 길이가 같아지면 더 이상 탐색하지 않고 return한다.
풀이 원리: 
(1) board의 모든 좌표를 순회하며, dfs 탐색을 시작한다. 
(2) dfs 탐색 중, 현재 좌표의 board[i][j]를 path에 추가한다. 
(3) path의 길이가 word의 길이와 같아지면, path와 word를 비교하여 같으면 true, 다르면 false를 return한다.
(4) path의 길이가 word의 길이보다 작으면, 상하좌우로 이동하며 dfs 탐색을 이어간다. 
(5) dfs 탐색이 끝나면, 현재 좌표를 방문하지 않은 상태로 되돌린다. (Backtracking)
(6) board의 모든 좌표를 순회하며, dfs 탐색을 이어간다. dfs 탐색 중, path와 word가 같아지면 true를 return하고, 모든 좌표를 순회했음에도 불구하고 path와 word가 같아지지 않으면 false를 return한다.
*/
// const DIRECTION_BOARD = [
//   [0, 1],
//   [0, -1],
//   [1, 0],
//   [-1, 0],
// ]
// const INITIAL_PATH = ""

// const isSameWord = (word: string, path: string) => word === path
// const exist = (board: string[][], word: string): boolean => {
//   const h = board.length
//   const w = board[0].length

//   const visited: boolean[][] = Array.from({ length: h }, () =>
//     new Array(w).fill(false),
//   )

//   const dfs = (i: number, j: number, path: string): boolean => {
//     path += board[i][j]

//     if (path.length === word.length) {
//       return isSameWord(word, path)
//     }

//     for (const [di, dj] of DIRECTION_BOARD) {
//       const ni = i + di
//       const nj = j + dj

//       // Boundary Check
//       if (ni >= 0 && ni < h && nj >= 0 && nj < w && !visited[ni][nj]) {
//         if (dfs(ni, nj, path)) {
//           return true
//         }
//       }
//     }

//     visited[i][j] = false
//     return false
//   }

//   for (let i = 0; i < h; i++) {
//     for (let j = 0; j < w; j++) {
//       if (dfs(i, j, INITIAL_PATH)) {
//         return true
//       }
//     }
//   }

//   return false
// }
