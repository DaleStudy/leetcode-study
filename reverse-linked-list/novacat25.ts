/*
[2차 풀이]
시간 복잡도: O(n)
공간 복잡도: O(1)
풀이 기법: Three pointers(prev, curr, next)
원리: 
(1) 현재 curr Node는 Iteration에서 돌아가는 head를 기준으로 할 것.
(2) 1->2->3->4->5 기준으로, 각 Node를 순회하면서 1->null => 2->1->null => 3->2->1->null => ... 순서로 돌아야 함. 이것을 나타내면 아래와 같음.
- prev는 순회를 돌기 전까지는 null로 Initialise
- curr.next = prev. 다만, curr.next 값은 이럴 경우 기억할 수 없기에 const next로 별도로 선언하여 curr.next 값을 암기시켜야 함.
- curr.next = prev로 재할당된 이후에는 prev 값이 curr를 물려받도록 함.
- 이후에는 curr 참조를 next로 돌림.
- curr의 head가 Null이 될 때까지 반복함.
*/
class ListNode {
  val: number
  next: ListNode | null
  constructor(val?: number, next?: ListNode | null) {
    this.val = val === undefined ? 0 : val
    this.next = next === undefined ? null : next
  }
}

const reverseList = (head: ListNode | null): ListNode | null => {
  let prev: ListNode | null = null
  let curr = head

  while (curr) {
    const next = curr.next
    curr.next = prev
    prev = curr
    curr = next
  }

  return prev
}

/*
[1차 풀이]
시간 복잡도: O(n)
공간 복잡도: O(n)
풀이 기법: 단일 연결 리스트를 순회하면서 각 노드를 새로운 리스트의 앞에 추가하여 역순으로 만드는 방식으로 문제를 해결함.
원리: 기존 리스트의 각 노드를 순회하면서 새로운 노드를 생성하고, 그 노드의 next를 이전에 생성된 노드로 연결하여 역순으로 리스트를 구성함. 최종적으로 역순으로 구성된 리스트의 헤드를 반환함.
피드백 및 주의점: 새로운 노드를 생성하는 방식으로 구현하였으므로, 공간 복잡도가 O(n)임. 만약 기존 리스트를 직접 수정하여 역순으로 만들고자 한다면, 포인터를 조작하여 in-place로 구현할 수 있으며, 이 경우 공간 복잡도를 O(1)로 줄일 수 있음.
*/
// class ListNode {
//   val: number
//   next: ListNode | null
//   constructor(val?: number, next?: ListNode | null) {
//     this.val = val === undefined ? 0 : val
//     this.next = next === undefined ? null : next
//   }
// }

// const reverseList = (head: ListNode | null): ListNode | null => {
//   let prev: ListNode | null = null
//   let curr = head

//   while (curr) {
//     const next = curr.next
//     curr.next = prev
//     prev = curr
//     curr = next
//   }

//   return prev
// }
