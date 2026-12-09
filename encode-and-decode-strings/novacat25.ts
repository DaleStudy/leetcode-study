/*
[2차 풀이]
시간 복잡도 및 공간 복잡도: O(n * k), n은 문자열 배열의 길이, k는 평균 문자열의 길이(변동 없음)
풀이: 문제의 Constraint를 이용하여, 정해진 HEADER_LENGTH 값으로 길이 HEADER를 준다. 
HEADER_LENGTH 값은 4로 고정이며, HEADER_LENGTH 단위로 읽고 substring 연산 수행이 가능하므로 훨씬 간결해진다.
(":;" 혹은 "##" 등의 구분자를 넣지 않고 구현 가능)
*/
class Solution {
  private static readonly HEADER_LENGTH = 4
  /**
   * @param {string[]} strs
   * @returns {string}
   */
  encode(strs: string[]): string {
    let encodedString = ""
    for (const str of strs) {
      const len = str.length
      const encodedLen = len.toString().padStart(Solution.HEADER_LENGTH, "0")
      encodedString += `${encodedLen}${str}`
    }

    return encodedString
  }

  /**
   * @param {string} str
   * @returns {string[]}
   */
  decode(str: string): string[] {
    const arr: string[] = []
    let i = 0

    while (i < str.length) {
      // ① 길이 정보 탐색
      const wordLength = parseInt(str.substring(i, i + Solution.HEADER_LENGTH))

      // ② 원본 문자열 추출 후 idx 최신화
      arr.push(
        str.slice(
          i + Solution.HEADER_LENGTH,
          i + Solution.HEADER_LENGTH + wordLength,
        ),
      )
      i += Solution.HEADER_LENGTH + wordLength
    }

    return arr
  }
}

/*
[1차 풀이]
시간 복잡도: O(n * k), n은 문자열 배열의 길이, k는 평균 문자열의 길이
공간 복잡도: O(n * k), n은 문자열 배열의 길이, k는 평균 문자열의 길이
풀이: 문자열 배열을 하나의 문자열로 인코딩하고, 다시 디코딩하는 방법을 구현한다.
- encode: 각 문자열의 길이와 구분자를 이용하여 문자열을 연결한다. 예: "3:abc4:defg" (길이:3, 문자열:abc, 길이:4, 문자열:defg)
- decode: 구분자를 기준으로 길이를 추출하고, 해당 길이만큼의 문자열을 잘라서 배열에 추가한다.   
*/
// class Solution {
//   private static readonly ENCODE_C = ":;"
//   /**
//    * @param {string[]} strs
//    * @returns {string}
//    */
//   encode(strs: string[]): string {
//     let encodedString = ""
//     for (const str of strs) {
//       const len = str.length
//       encodedString += `${len}${Solution.ENCODE_C}${str}`
//     }

//     return encodedString
//   }

//   /**
//    * @param {string} str
//    * @returns {string[]}
//    */
//   decode(str: string): string[] {
//     const n = Solution.ENCODE_C.length
//     const arr: string[] = []
//     let i = 0

//     while (i < str.length) {
//       let idxNum = ""

//       // ① 길이 정보 탐색
//       while (i < str.length && str[i] !== Solution.ENCODE_C[0]) {
//         idxNum += str[i]
//         i++
//       }

//       // ② i를 구분자 길이만큼 이동
//       i += n

//       // ③ 원본 문자열 추출 후 idx 최신화
//       const wordLength = parseInt(idxNum)
//       arr.push(str.slice(i, i + wordLength))
//       i += wordLength
//     }

//     return arr
//   }
// }
