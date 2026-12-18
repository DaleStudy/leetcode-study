/*
[1차 풀이]
시간 복잡도: O(n^2)
공간 복잡도: O(n)
풀이 기법: Dynamic Programming을 이용하여 각 원소를 끝으로 하는 가장 긴 증가하는 부분 수열의 길이를 계산하고, 그 중 최대값을 반환함.
피드백: 시간 복잡도를 O(n log n)으로 줄일 수 있는 방법이 존재함.(이진 탐색)
*/
const lengthOfLIS = (nums: number[]): number => {
  const numSet: Set<number> = new Set()
  for (let i = 0; i < nums.length; i++) {
    if (!numSet.has(nums[i])) {
      numSet.add(nums[i])
      const nextGreater = Array.from(numSet).filter((x) => x > nums[i])

      if (nextGreater.length > 0) {
        numSet.delete(Math.min(...nextGreater))
      }
    }
  }

  return numSet.size
}
