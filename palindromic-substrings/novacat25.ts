/*
시간 복잡도: O(n^2): n: 문자열 s의 길이
공간 복잡도: O(1) -> 입력 크기와 무관하게 대문자 알파벳 26개만 사용하므로, 공간 복잡도는 O(1)임.
풀이 기법: Expand Around Center 기법. 문자열의 각 문자를 중심으로 좌우로 확장하면서 팰린드롬 여부를 체크하고, 최대 길이를 갱신하는 방식으로 문제를 해결함.
원리: 문자열의 각 문자를 중심으로 좌우로 확장하면서, 좌우 문자가 동일한 경우에만 확장을 계속 진행하고, 좌우 문자가 다르면 확장을 종료함. 이때, 홀수 길이와 짝수 길이의 팰린드롬을 모두 고려하여 최대 길이를 갱신함.
추가 과제: 이 상태에서 시간 복잡도를 O(n)으로 줄일 수 있는 방법이 존재함. (Manacher's Algorithm)
*/
const countSubstrings = (s: string): number => {
  let count = 0
  const len = s.length

  for (let centerIdx = 0; centerIdx < len * 2 - 1; centerIdx++) {
    let left = centerIdx >> 1
    let right = (centerIdx + 1) >> 1

    while (left >= 0 && right < len && s[left] === s[right]) {
      count++

      left--
      right++
    }
  }

  return count
}
