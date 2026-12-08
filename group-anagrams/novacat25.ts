/*
시간 복잡도: O(n * m) - n은 strs의 길이, m은 각 단어의 평균 길이
공간 복잡도: O(n * m) - n은 strs의 길이, m은 각 단어의 평균 길이
풀이 기법: 각 단어를 구성하는 알파벳의 개수를 세어, 이를 Key로 하여 Map에 저장.
- 문제 Constraints 상 strs[i]는 소문자로만 이루어져 있으므로 알파벳 개수 배열을 Key로 활용할 수 있다. 빈도수 체크 역시 O(m)으로 가능하다.
- 다른 풀이인 정렬의 경우 O(m log m)으로 Key를 생성해야 하므로 빈도수 체크를 활용하는 것이 더 효율적이다.
*/
const BASE_CHAR_CODE = "a".charCodeAt(0)

const getCodeIndex = (code: number) => code - BASE_CHAR_CODE
const formatCodeIndex = (code: number) => code + BASE_CHAR_CODE

const groupAnagrams = (strs: string[]): string[][] => {
  const anagramMap = new Map<string, string[]>()

  for (const word of strs) {
    const charCount = new Array<number>(26).fill(0)
    for (const char of word) {
      const code = char.charCodeAt(0)
      charCount[getCodeIndex(code)]++
    }

    const keyPairs: string[] = []

    // 순차적으로 정렬하기에 key가 겹칠 일이 없다.
    for (let i = 0; i < 26; i++) {
      if (charCount[i] > 0) {
        const char = String.fromCharCode(formatCodeIndex(i))
        keyPairs.push(`${char}:${charCount[i]}`)
      }
    }
    const key = keyPairs.join(",") // Key를 문자열로 변환하여 Map에 저장. 예: "a:2,b:1,c:3"

    if (!anagramMap.has(key)) {
      anagramMap.set(key, [])
    }

    // TypeScript의 Map은 Key가 존재하지 않을 경우 undefined를 반환하므로, ! 연산자를 사용하여 null이 아님을 보장하고 push를 수행한다.
    // if(!anagramMap.has(key))의 경우 TS로 타입 가드가 작동하지 않아, anagramMap.get(key)!.push(word)로 작성함.
    anagramMap.get(key)!.push(word)
  }

  const answerArr: string[][] = Array.from(anagramMap.values())

  return answerArr
}
