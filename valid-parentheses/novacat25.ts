/*
[3차 풀이]
시간 복잡도: O(n)
공간 복잡도: O(n)
풀이 방법: In-place Stack을 통해 별도의 Stack 공간을 활용하지 않고 구현함.
특이 사항: JavaScript의 문자열은 불변(Immutable)이라, C++ 예시 코드처럼 s[++top] = s[i]처럼 연산할 수 없다. 따라서 불가피하게 문자열을 split하여 O(n) 크기의 배열을 만들어서 조작해야 함.
*/
const isEmpty = (idx: number) => idx === -1

const isValid = (s: string): boolean => {
  // Line 9: Char 13: error TS2542: Index signature in type 'String' only permits reading.
  const copiedStr = s.split("")
  let top = -1
  const parenthesesMap: Record<string, string> = {
    "(": ")",
    "[": "]",
    "{": "}",
  }

  for (let i = 0; i < copiedStr.length; i++) {
    if (copiedStr[i] in parenthesesMap) {
      copiedStr[++top] = copiedStr[i]
    } else {
      if (top === -1) return false
      if (parenthesesMap[copiedStr[top]] !== copiedStr[i]) {
        return false
      }
      top--
    }
  }

  return isEmpty(top)
}

/*
[2차 풀이]
시간 복잡도: O(n)
공간 복잡도: O(n)
풀이 원리: Stack + Record를 통한 코드 최적화
*/
// const isStackEmpty = (stk: string[]) => stk.length === 0

// function isValid(s: string): boolean {
//   const parenthesesStack: string[] = []
//   const parenthesesMatchMap: Record<string, string> = {
//     "}": "{",
//     "]": "[",
//     ")": "(",
//   }

//   for (const p of s) {
//     if (parenthesesMatchMap[p]) {
//       if (
//         isStackEmpty(parenthesesStack) ||
//         parenthesesStack.pop() !== parenthesesMatchMap[p]
//       )
//         return false
//     } else {
//       parenthesesStack.push(p)
//     }
//   }

//   return isStackEmpty(parenthesesStack)
// }

/*
[1차 풀이]
시간 복잡도: O(n)
공간 복잡도: O(n)
풀이 원리: Stack 활용
피드백:
- (1) 코드가 좀 많이 지저분함.
- (2) Map, Record를 활용할 수 있고, 공간 복잡도까지 절약할 수 있는 방법을 떠올릴 것.
*/
// const isStackEmpty = (stk: string[]) => stk.length === 0

// const isValid = (s: string): boolean => {
//   const parenthesesStack: string[] = []
//   const brackets = {
//     left: "(",
//     right: ")",
//   }
//   const squareBrackets = {
//     left: "[",
//     right: "]",
//   }
//   const braces = {
//     left: "{",
//     right: "}",
//   }

//   for (const p of s) {
//     const lastIdx = parenthesesStack.length - 1

//     // Stack push
//     if (p === brackets.left) {
//       parenthesesStack.push(brackets.left)
//       continue
//     }
//     if (p === squareBrackets.left) {
//       parenthesesStack.push(squareBrackets.left)
//       continue
//     }
//     if (p === braces.left) {
//       parenthesesStack.push(braces.left)
//       continue
//     }

//     if (isStackEmpty(parenthesesStack)) {
//       if (
//         p === brackets.right ||
//         p === squareBrackets.right ||
//         p === braces.right
//       ) {
//         return false
//       }
//     } else {
//       if (parenthesesStack[lastIdx] === brackets.left) {
//         if (p === brackets.right) {
//           parenthesesStack.pop()
//         } else {
//           return false
//         }
//       }
//       if (parenthesesStack[lastIdx] === squareBrackets.left) {
//         if (p === squareBrackets.right) {
//           parenthesesStack.pop()
//         } else {
//           return false
//         }
//       }
//       if (parenthesesStack[lastIdx] === braces.left) {
//         if (p === braces.right) {
//           parenthesesStack.pop()
//         } else {
//           return false
//         }
//       }
//     }
//   }

//   return isStackEmpty(parenthesesStack)
// }
