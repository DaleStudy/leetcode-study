/*
시간 복잡도: O(n)
공간 복잡도: O(n)
풀이 기법: 단일 연결 리스트를 순회하면서 각 노드를 새로운 리스트의 앞에 추가하여 역순으로 만드는 방식으로 문제를 해결함.
원리: 기존 리스트의 각 노드를 순회하면서 새로운 노드를 생성하고, 그 노드의 next를 이전에 생성된 노드로 연결하여 역순으로 리스트를 구성함. 최종적으로 역순으로 구성된 리스트의 헤드를 반환함.
피드백 및 주의점: 새로운 노드를 생성하는 방식으로 구현하였으므로, 공간 복잡도가 O(n)임. 만약 기존 리스트를 직접 수정하여 역순으로 만들고자 한다면, 포인터를 조작하여 in-place로 구현할 수 있으며, 이 경우 공간 복잡도를 O(1)로 줄일 수 있음.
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
  let tempHead: ListNode | null = head
  let reversedNode: ListNode | null = null
  while (tempHead) {
    const newNode = new ListNode(tempHead.val)

    newNode.next = reversedNode
    reversedNode = newNode

    tempHead = tempHead.next
  }

  return reversedNode
}
