# TC: O(n), head의 수만큼 순회 
# SC: O(1), 3개의 포인터를 활용하기 때문에 O(1)
# 풀이
# - 1. 이전, 현재, 다음 노드를 활용하여 링크드리스트 뒤집기
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev_node = None
        current_node = head
        
        while(current_node):
            next_node = current_node.next
            current_node.next = prev_node

            prev_node = current_node
            current_node = next_node
        
        return prev_node
        
