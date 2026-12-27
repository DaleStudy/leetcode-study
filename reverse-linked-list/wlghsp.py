"""
TC: O(N) - 모든 노드를 한 번씩 순회
SC: O(1) - 노드 참조를 위한 변수만 사용
"""
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        curr = head
        prev = None

        while curr:
            # 연결 방향을 변경하기 전에 다음 노드의 참조를 보존
            next_node = curr.next 
            curr.next = prev
            prev = curr
            curr = next_node

        return prev
        
