"""
N: list1의 노드 개수
M: list2의 노드 개수

TC : O(N + M)
- 두 연결 리스트의 노드를 비교하면서 순차적으로 탐색한다
- 최악의 경우 두 리스트의 전체 노드 개수에 비례하여 연산을 수행한다 
SC: O(1)
- 기존 노드를 재사용하여 연결하므로 별도의 리스트를 생성하지 않는다
- dummy 노드와 current 포인터 등 상수 크기의 추가 공간만 사용한다

"""
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        current = dummy

        while list1 and list2:
            if list1.val < list2.val:
                current.next = list1
                list1.next = list1
            else:
                current.next = list2
                list2.next = list2

            current = current.next

        current.next = list1 if list1 else list2

        return dummy.next
