# TC: O(n), head의 수만큼 순회 
# SC: O(n), head의 공간만큼 보유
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
        
