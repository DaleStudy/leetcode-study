# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# 풀이2) answer 리스트 대신 노드 간 연결
# Time: O(m+n), Space: O(1) 공간복잡도를 줄일 수 있다는 것이 핵심
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()  # 리뷰 피드백 후 수정 (initial -> dummy) 결과 리스트 앞에 두는 빈 노드, 고정
        last = dummy  # 리뷰 피드백 후 수정 (move -> last) 결과 리스트의 마지막 노드
        while list1 and list2:
            if list1.val <= list2.val:
                last.next = list1  # list1 연결
                list1 = list1.next  # 그다음 노드로 넘어감
            else:
                last.next = list2  # list2 연결
                list2 = list2.next
            last = last.next  # 결과의 마지막 노드로 이동
        last.next = list1 or list2  # 남은 리스트를 통째로 연결
        return dummy.next


# # 풀이1) (다른 풀이 더 고민 예정)
# # Time: O(n+m), Space: O(n+m) n: list1의 노드 개수, m: list2의 노드 개수
# class Solution:
#     def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
#         answer = []
#         while list1 and list2:
#             if list1.val <= list2.val:
#                 answer.append(list1.val)
#                 list1 = list1.next  # 그다음 노드로 넘어감
#             else:
#                 answer.append(list2.val)
#                 list2 = list2.next
#         while list1:  # list1에 아직 원소가 남아있을 경우 전부 push
#             answer.append(list1.val)
#             list1 = list1.next
#         while list2:  # list2에 아직 원소가 남아있을 경우 전부 push
#             answer.append(list2.val)
#             list2 = list2.next
#         head = None  # 빈 리스트이면 None 반환 + 시작이 빈 list
#         for elem in answer[::-1]:
#             head = ListNode(elem, head)
#         return head

