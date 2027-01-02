/*
시간 복잡도: O(26 * n): n: 문자열 s의 길이
공간 복잡도: O(1) -> 입력 크기와 무관하게 대문자 알파벳 26개만 사용하므로, 공간 복잡도는 O(1)임.
풀이 기법: Sliding Window + JS Array 기법. Sliding Window를 이용하여 문자열을 순회하면서, 현재 윈도우 내에서 가장 많이 등장한 문자의 개수를 기준으로, k개의 문자를 교체하여 최대 길이를 갱신하는 방식으로 문제를 해결함.
원리: 왼쪽 포인터(lp)와 오른쪽 포인터(rp)를 이용하여 현재 슬라이딩 윈도우의 범위를 정의하고, Array를 사용하여 현재 윈도우 내의 각 문자의 등장 횟수를 체크함. 현재 윈도우 내에서 가장 많이 등장한 문자의 개수를 기준으로, k개의 문자를 교체하여 최대 길이를 갱신함.
추가 과제: 이 상태에서 시간 복잡도를 O(n)으로 줄일 수 있는 방법이 존재함. (현재 윈도우 내에서 가장 많이 등장한 문자의 개수를 매번 계산하지 않고, 이전 윈도우에서의 최대 등장 횟수를 유지하면서 갱신하는 방식으로 구현 가능)
*/
const UPPER_CASE_BASE_INDEX = 65

const getPointDistance = (lp: number, rp: number) => rp - lp + 1

const characterReplacement = (s: string, k: number): number => {
  const getCodeIdx = (idx: number) => s.charCodeAt(idx) - UPPER_CASE_BASE_INDEX

  // freq Array for Uppercase English letters
  const freqArr = new Array(26).fill(0)
  let lp = 0,
    maxLen = 0

  for (let rp = 0; rp < s.length; rp++) {
    freqArr[getCodeIdx(rp)]++

    // Shrink window until it's valid
    while (getPointDistance(lp, rp) - Math.max(...freqArr) > k) {
      freqArr[getCodeIdx(lp)]--
      lp++
    }
    maxLen = Math.max(maxLen, rp - lp + 1)
  }
  return maxLen
}
