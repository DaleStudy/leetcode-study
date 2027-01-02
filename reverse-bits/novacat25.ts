/*
[1차 풀이]
시간 복잡도: O(1)
공간 복잡도: O(1)
풀이 원리: Bit by Bit Reversal
원리: 32비트 기준의 숫자를 기준으로 BitWise 연산을 통해 문제를 해결함.
result를 0으로 Initialise, 이후 n의 끝 자리(오른쪽)를 차례로 result에 붙인다. result는 n의 끝 부분 숫자가 붙을 때마다 << 1 연산으로 왼쪽으로 shift한다.
매 연산마다 n의 비트를 오른쪽으로 shift하며, JS의 숫자는 32비트가 기준이므로 총 32회의 연산을 수행한다.

(1) << 1: 왼쪽으로 비트를 당기고, 오른쪽에 0 추가 (x2 연산과 원리 동일)
(2) n & 1: n의 1의 자리를 취함
(3) >>>= 1: n의 비트를 전체적으로 오른쪽으로 당김.
*/
const reverseBits = (n: number): number => {
  let result = 0
  for (let i = 0; i < 32; i++) {
    result = (result << 1) | (n & 1)
    n >>>= 1
  }

  return result >>> 0
}
