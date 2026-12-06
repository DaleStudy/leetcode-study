# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    # Time: O(n + m) | Space: O(1)
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        listNode = ListNode()
        head = listNode

        while list1 and list2:
            if list1.val < list2.val:
                listNode.next = list1
                list1 = list1.next
            else:
                listNode.next = list2
                list2 = list2.next
            listNode = listNode.next
        listNode.next = list1 or list2
            
        return head.next

