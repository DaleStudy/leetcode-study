# TC: O(n + m), 리스트 갯수만큼 재귀호출
# SC: O(n + m)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if list1 == None or (list2 != None and list1.val > list2.val):
            list1, list2 = list2, list1
        
        if list1:
            list1.next = self.mergeTwoLists(list1.next, list2)
        
        return list1

