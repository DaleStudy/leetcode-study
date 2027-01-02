/*
[2차 풀이]
시간 복잡도: O(n): n: 문자열 s의 길이
공간 복잡도: O(n): n: 문자열 s의 길이
풀이 기법: Manacher's Algorithm 기법. 문자열을 변환하여, 각 문자를 중심으로 좌우로 확장하면서 팰린드롬 여부를 체크하고, 최대 길이를 갱신하는 방식으로 문제를 해결함.
원리: 
- 문자열을 변환하여, 각 문자를 중심으로 좌우로 확장하면서, 좌우 문자가 동일한 경우에만 확장을 계속 진행하고, 좌우 문자가 다르면 확장을 종료함. 이때, 홀수 길이와 짝수 길이의 팰린드롬을 모두 고려하여 최대 길이를 갱신함. 최종적으로 각 중심에서의 팰린드롬 반지름 정보를 이용하여 팰린드롬의 개수를 계산함.
- 회문 길이가 짝수/홀수인 경우 모두 상관없이 # 문자를 이용하여 문자열을 변환함으로써, 모든 회문 길이를 홀수로 만들어 처리함.
*/
const manacherArr = (s: string): number[] => {
  const encodeString = "#" + s.split("").join("#") + "#"
  const len = encodeString.length
  const p: number[] = new Array(len).fill(0)

  let lp = 0,
    rp = 0

  for (let i = 0; i < len; i++) {
    p[i] = i < rp ? Math.min(rp - i, p[lp + (rp - i)]) : 0
    while (
      i + p[i] + 1 < len &&
      i - p[i] - 1 >= 0 &&
      encodeString[i + p[i] + 1] === encodeString[i - p[i] - 1]
    ) {
      p[i]++
    }

    if (i + p[i] > rp) {
      lp = i - p[i]
      rp = i + p[i]
    }
  }

  return p
}

function countSubstrings(s: string): number {
  const p = manacherArr(s)
  let result = 0

  for (const i of p) {
    result += Math.floor((i + 1) / 2)
  }

  return result
}

/*
[1차 풀이]
시간 복잡도: O(n^2): n: 문자열 s의 길이
공간 복잡도: O(1) -> 입력 크기와 무관하게 대문자 알파벳 26개만 사용하므로, 공간 복잡도는 O(1)임.
풀이 기법: Expand Around Center 기법. 문자열의 각 문자를 중심으로 좌우로 확장하면서 팰린드롬 여부를 체크하고, 최대 길이를 갱신하는 방식으로 문제를 해결함.
원리: 문자열의 각 문자를 중심으로 좌우로 확장하면서, 좌우 문자가 동일한 경우에만 확장을 계속 진행하고, 좌우 문자가 다르면 확장을 종료함. 이때, 홀수 길이와 짝수 길이의 팰린드롬을 모두 고려하여 최대 길이를 갱신함.
추가 과제: 이 상태에서 시간 복잡도를 O(n)으로 줄일 수 있는 방법이 존재함. (Manacher's Algorithm)
*/
// const countSubstrings = (s: string): number => {
//   let count = 0
//   const len = s.length

//   for (let centerIdx = 0; centerIdx < len * 2 - 1; centerIdx++) {
//     let left = centerIdx >> 1
//     let right = (centerIdx + 1) >> 1

//     while (left >= 0 && right < len && s[left] === s[right]) {
//       count++

//       left--
//       right++
//     }
//   }

//   return count
// }
