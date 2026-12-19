/*
시간 복잡도: O(n)
공간 복잡도: O(1)
풀이 기법: Two Pointer를 이용하여 양 끝에서부터 시작하여 가장 큰 면적을 계산하고, 더 작은 높이를 가진 포인터를 이동시키면서 최대 면적을 갱신하는 방식으로 문제를 해결함.
원리: width는 두 포인터 사이의 거리(j - i), height는 두 포인터 중 더 작은 높이(Math.min(height[i], height[j]))를 사용하여 면적을 계산함.
포인터를 이동시키는 이유는 더 작은 높이를 가진 포인터를 이동시켜서 더 큰 높이를 가진 포인터와의 거리를 줄이면서 최대 면적을 찾기 위함.
피드백 및 주의점: Largest Rectangular Area in a Histogram 문제와 달리, 이 문제는 Monotonic Stack 기법을 사용하지 않고 Two Pointer 기법으로 해결할 수 있음. 또한, 포인터를 이동시키는 조건을 잘 이해하고 구현해야 함.
*/
const maxArea = (height: number[]): number => {
  let startIdx = 0
  let endIdx = height.length - 1
  let maxWaterArea = 0

  while (startIdx < endIdx) {
    const width = endIdx - startIdx
    const startHeight = height[startIdx]
    const endHeight = height[endIdx]

    const h = Math.min(startHeight, endHeight)
    const calculatedArea = width * h
    maxWaterArea = Math.max(maxWaterArea, calculatedArea)

    if (startHeight < endHeight) {
      startIdx++
    } else {
      endIdx--
    }
  }

  return maxWaterArea
}
