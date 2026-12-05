/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
// Time: O(N) 
// Space: O(1)
class Solution {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        
        while(list1 && list2) {
            if (list1 -> val < list2 -> val) {
                tail -> next = list1;
                list1 = list1 -> next;
            } else {
                tail -> next = list2;
                list2 = list2 -> next;
            }
            tail = tail -> next;
        }

        if(list1) tail -> next = list1;
        else if(list2) tail -> next = list2;

        return dummy -> next;
    }
};
