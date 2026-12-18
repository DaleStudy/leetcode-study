/*
[1차 풀이]
시간 복잡도: O(n^2)
공간 복잡도: O(n)
풀이 기법: Set 을 이용하여 중복된 값을 제거하고, 각 원소에 대해 자신보다 큰 값 중 가장 작은 값을 찾아 Set에서 제거하는 방식으로 문제를 해결함.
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
