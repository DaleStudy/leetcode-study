/* 
시간 복잡도(TC): O(log n)
공간 복잡도(SC): O(1)
풀이: Binary Search를 이용하여 O(log n) 시간 이내에 답을 구한다.
조건: 
- 모든 Item을 Search하는 Linear Search는 시간 복잡도가 O(n)이므로 문제 요구사항을 위배한다.
- 모든 item 값은 unique하다. => 중복된 값이 있는 경우라면 index 연산이 애매해지겠으나, 모든 값이 유일하다면 Binary Search를 일관되게 보장할 수 있다.

Binary Search를 적용할 수 있는 조건
- 반드시 해당 배열이 정렬되어 있어야 한다.
- Input Array의 경우에는 완전히 정렬되어 있지는 않으나, 'n번 rotate 후 원래의 배열로 돌아간다 = 2개의 Sort된 배열이 합쳐져 있다'는 조건으로 간주되어 Binary Search 적용이 가능하다.
- 분기는 다음과 같다.
  - nums[mid] > nums[right]인 경우 => left ~ mid 구간까지는 더 큰 값이 들어 있는 sorted Array임이 자명하므로, mid까지 포함하지 않고 left = mid + 1로 배제하여 탐색 범위를 크게 줄인다.
  - nums[mid] <= nums[right]인 경우 => mid ~ right 구간은 sorted & ascending 상태가 보장된다. minimum value는 mid가 될 수도 있으므로 right 값에 mid를 덮어씌운다.
*/

const findMin = (nums: number[]): number => {
  let left = 0
  let right = nums.length - 1

  if (nums[left] < nums[right]) return nums[left]

  while (left < right) {
    const mid = Math.floor(left + (right - left) / 2)
    if (nums[mid] > nums[right]) {
      left = mid + 1
    } else {
      right = mid
    }
  }

  return nums[left]
}
