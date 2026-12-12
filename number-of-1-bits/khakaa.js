/**
 * Complexity:
 * - Time: O(log n)
 * - Space:	O(log n)
 */

/**
 * @param {number} n
 * @return {number}
 */
var hammingWeight = function (n) {
  const binaryNumber = n.toString(2);
  let oneBitsCount = 0;

  for (const bit of binaryNumber) {
    oneBitsCount += Number(bit);
  }

  return oneBitsCount;
};
