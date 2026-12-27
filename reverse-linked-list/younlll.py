class Solution:
    # Time:O(n) | Space:O(1)
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        curr_node = head
        prev_node = None

        while curr_node:
            next_node = curr_node.next
            curr_node.next = prev_node
            prev_node = curr_node
            curr_node = next_node
        
        return prev_node
        
