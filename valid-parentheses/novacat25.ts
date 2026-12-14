/*
[2차 풀이]
시간 복잡도: O(n)
공간 복잡도: O(n)
풀이 원리: Stack + Record를 통한 코드 최적화
*/
const isStackEmpty = (stk: string[]) => stk.length === 0

function isValid(s: string): boolean {
  const parenthesesStack: string[] = []
  const parenthesesMatchMap: Record<string, string> = {
    "}": "{",
    "]": "[",
    ")": "(",
  }

  for (const p of s) {
    if (parenthesesMatchMap[p]) {
      if (
        isStackEmpty(parenthesesStack) ||
        parenthesesStack.pop() !== parenthesesMatchMap[p]
      )
        return false
    } else {
      parenthesesStack.push(p)
    }
  }

  return isStackEmpty(parenthesesStack)
}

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
