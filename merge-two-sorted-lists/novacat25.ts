/*
핵심 팁
문제에서 주어지는 list1 = [1,2,4] 및 list2 = [1,3,4]는 그대로 배열을 쓰는 것이 아니다!! (constructor 부분 주목)
const list1 = new ListNode(1, new ListNode(2, new ListNode(4))) // [1] -> [2] -> [4] -> null
const list2 = new ListNode(1, new ListNode(3, new ListNode(4))) // [1] -> [3] -> [4] -> null
*/

class ListNode {
  val: number
  next: ListNode | null
  constructor(val?: number, next?: ListNode | null) {
    this.val = val === undefined ? 0 : val
    this.next = next === undefined ? null : next
  }
}

/*
[2차 풀이]
시간 복잡도: O(n + m)
공간 복잡도: O(n + m) -> O(1)
풀이 기법: Iterative(Dummy Node)로 문제 분해 + Call Stack 기법 대신 객체 참조(Reference)와 포인터 이동을 통해 공간 복잡도를 절약함.
풀이 원리: 
(1) tail.next = list1 or list2로 dummy의 객체 속성을 변경시킨다.
(2) list1 = list1.next or list2 = list2.next로 입력 리스트의 참조를 이동한다.
(3) tail = tail.next로 결과 리스트의 참조를 이동한다.

이 과정에서 dummy는 시작 위치를 그대로 저장하고 있는다.
 */

const mergeTwoLists = (
  list1: ListNode | null,
  list2: ListNode | null,
): ListNode | null => {
  const dummyNode = new ListNode(0)
  let tail = dummyNode

  while (list1 !== null && list2 !== null) {
    if (list1.val <= list2.val) {
      tail.next = list1
      list1 = list1.next
    } else {
      tail.next = list2
      list2 = list2.next
    }
    tail = tail.next
  }

  tail.next = list1 !== null ? list1 : list2
  const answerNode = dummyNode.next

  return answerNode
}

/*
[1차 풀이]
시간 복잡도: O(n + m)
공간 복잡도: O(n + m)
풀이 기법: Recursion

Self Feedback:
- 최초 풀이에서는 Linked List의 구조 및 재귀적 문제 분해에 대한 이해 부족으로 아이디어를 독립적으로 도출하지 못했다.
- 외부 해설에서 원리를 참고한 뒤 직접 구현하여 정답에 도달했다.
- 이후 ListNode의 constructor와 객체 참조를 확인하며 자료구조에 대한 이해를 보완했다.
- 손풀이를 통해 재귀 호출의 인자 변화, Base case 및 반환 과정까지 추적했다.
- 추후 해설 없이 재귀 풀이를 재구현할 필요가 있다.
 */

// const mergeTwoLists = (
//   list1: ListNode | null,
//   list2: ListNode | null,
// ): ListNode | null => {
//   // Base cases
//   if (!list1) return list2
//   if (!list2) return list1

//   if (list1.val <= list2.val) {
//     list1.next = mergeTwoLists(list1.next, list2)
//     return list1
//   } else {
//     list2.next = mergeTwoLists(list1, list2.next)
//     return list2
//   }
// }
