/*
시간 복잡도: O(n)
공간 복잡도: O(min(n, a)) a: 알파벳 개수
풀이 기법: Sliding Window + JS Map 기법. Sliding Window의 큰 원리는 같으나, 중복 체크에 Set이 아닌 Map을 사용하여 해결.
원리: 왼쪽 포인터(lp)와 오른쪽 포인터(rp)를 이용하여 현재 슬라이딩 윈도우의 범위를 정의하고, Map을 사용하여 현재 윈도우 내의 중복된 문자를 체크함. 중복된 문자가 나타나면 lp를 이동시켜 중복을 제거하고, rp를 이동시키면서 최대 길이를 갱신함.
*/
const getDistance = (p1: number, p2: number) => p2 - p1 + 1

const lengthOfLongestSubstring = (s: string): number => {
  const n = s.length
  let maxLen = 0
  let lp = 0
  const slidedWindowMap = new Map<string, number>()

  for (let rp = 0; rp < n; rp++) {
    const c = s[rp]
    if (slidedWindowMap.has(c)) {
      const cIdx = slidedWindowMap.get(c)
      if (cIdx !== undefined && cIdx >= lp) {
        lp = cIdx + 1
      }
    }

    slidedWindowMap.set(c, rp)
    maxLen = Math.max(maxLen, getDistance(lp, rp))
  }

  return maxLen
}

/*
시간 복잡도: O(n)
공간 복잡도: O(min(n, a)) a: 알파벳 개수
풀이 기법: Sliding Window + JS Set 기법. Sliding Window를 이용하여 문자열을 순회하면서 중복된 문자가 나타나면 왼쪽 포인터를 이동시키고, 중복되지 않은 문자를 Set에 추가하여 최대 길이를 갱신하는 방식으로 문제를 해결함.
원리: 왼쪽 포인터(lp)와 오른쪽 포인터(rp)를 이용하여 현재 슬라이딩 윈도우의 범위를 정의하고, Set을 사용하여 현재 윈도우 내의 중복된 문자를 체크함. 중복된 문자가 나타나면 lp를 이동시켜 중복을 제거하고, rp를 이동시키면서 최대 길이를 갱신함.
피드백 및 주의점: 
- Set을 사용하여 중복된 문자를 체크하므로, 문자열의 길이가 길어질수록 공간 복잡도가 증가할 수 있음. 또한, 문자열에 포함된 문자 종류가 많을 경우에도 공간 복잡도가 증가할 수 있으므로, 이러한 점을 고려하여 구현해야 함.
추가 과제:
- Sliding Window 기법을 사용하여 문자열을 순회하면서 중복된 문자를 체크하는 방식으로 구현하였으므로, 시간 복잡도는 O(n)임. 그러나, Set을 사용하여 중복된 문자를 체크하는 방식으로 구현하였으므로, 공간 복잡도가 증가할 수 있음. 따라서, 이러한 점을 고려하여 구현해야 함.(Map)
*/
// const getDistance = (p1: number, p2: number) => p2 - p1 + 1

// const lengthOfLongestSubstring = (s: string): number => {
//   const n = s.length
//   let maxLen = 0
//   let lp = 0
//   const slidedWindow = new Set<string>()

//   for (let rp = 0; rp < n; rp++) {
//     while (slidedWindow.has(s[rp])) {
//       slidedWindow.delete(s[lp])
//       lp++
//     }
//     slidedWindow.add(s[rp])
//     maxLen = Math.max(maxLen, getDistance(lp, rp))
//   }
//   return maxLen
// }
