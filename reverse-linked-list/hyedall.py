"""
https://leetcode.com/problems/reverse-linked-list/description/

시간 복잡도 : O(n)
공간 복잡도 : O(n)
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode()

        while head:
            new_node = ListNode(head.val)
            new_node.next = dummy.next
            dummy.next = new_node
            head = head.next

        return dummy.next
