# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# 풀이3) 반복 - 앞에서부터 순회하며 각 노드의 next를 이전 노드로 돌림
# next를 바꾸면 다음 노드로 가는 링크가 끊기므로 nxt에 미리 저장
# 순회가 끝나면 prev가 원래 마지막 노드 = 새 head
# Time: O(n), Space: O(1)
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None                 # 원래 head는 뒤집으면 tail이 되므로 None을 가리켜야 함
        node = head
        while node:
            nxt = node.next
            node.next = prev
            prev = node
            node = nxt
        return prev


# 풀이2) 리스트 - 값을 리스트에 모은 뒤 뒤에서부터 꺼내 기존 노드의 val을 덮어씀
# 노드 연결은 유지하고 값만 교체
# Time: O(n), Space: O(n) - store
# class Solution:
#     def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         store = []
#         node = head
#         while node:
#             store.append(node.val)
#             node = node.next
#         node = head
#         while node:
#             node.val = store.pop()
#             node = node.next
#         return head


# 풀이1) 재귀 - 끝까지 내려간 뒤 돌아오면서 next 방향을 뒤집음 (ex1: 4로 돌아왔을 때 5.next = 4)
# 노드가 최대 5000개라 Python 기본 재귀 한도(1000)를 넘을 수 있어 반복 풀이도 작성
# Time: O(n), Space: O(n) - 재귀 호출 스택
# class Solution:
#     def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         def dfs(node):
#             if not node or not node.next:   # 빈 리스트 또는 마지막 노드
#                 return node
#             new_head = dfs(node.next)
#             node.next.next = node           # 다음 노드가 현재 노드를 가리키도록
#             node.next = None                # 기존 링크 제거, 위 줄보다 먼저 하면 node.next가 None이라 에러
#             return new_head
#         return dfs(head)
