/*
[2차 풀이]
시간 복잡도: O(n^2)(개선 안 됨)
공간 복잡도: O(n): dp[n]에 O(n)만큼 할당됨.
풀이 방법: DP를 통해 접근한다. 모든 원소는 최소한 자기 자신만큼의 subsequence length가 있으므로 dp[i] = 1로 Initialise 가능.
nums[j] < nums[i]일 때 dp[i] = max(dp[i], dp[j] + 1)이며, maxLen 역시 max로 매 i 분기마다 최신화함.
피드백: Binary Search를 통한 구현을 조금 더 시도해 볼 것.
*/
const lengthOfLIS = (nums: number[]): number => {
  const n = nums.length
  const dp = Array<number>(n).fill(1)
  let maxLen = 1

  for (let i = 1; i < n; i++) {
    for (let j = 0; j < i; j++) {
      if (nums[j] < nums[i]) {
        dp[i] = Math.max(dp[i], dp[j] + 1)
      }

      maxLen = Math.max(maxLen, dp[i])
    }
  }

  return maxLen
}

/*
[1차 풀이]
시간 복잡도: O(n^2)
공간 복잡도: O(n)
풀이 기법: Set 을 이용하여 중복된 값을 제거하고, 각 원소에 대해 자신보다 큰 값 중 가장 작은 값을 찾아 Set에서 제거하는 방식으로 문제를 해결함.
피드백: 시간 복잡도를 O(n log n)으로 줄일 수 있는 방법이 존재함.(이진 탐색)
*/
// const lengthOfLIS = (nums: number[]): number => {
//   const numSet: Set<number> = new Set()
//   for (let i = 0; i < nums.length; i++) {
//     if (!numSet.has(nums[i])) {
//       numSet.add(nums[i])
//       const nextGreater = Array.from(numSet).filter((x) => x > nums[i])

//       if (nextGreater.length > 0) {
//         numSet.delete(Math.min(...nextGreater))
//       }
//     }
//   }

//   return numSet.size
// }
