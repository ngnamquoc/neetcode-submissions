# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
         #approach 1: 2-pass 
    #    cur=head
    #    counter=0
    #    while cur:
    #     counter+=1
    #     cur=cur.next

    #    target_idx=counter-(n-1)
    #    cur=head
    #    counter=0
    #    prev=None
    #    while cur:
    #     counter+=1
    #     if counter==target_idx:
    #         if cur==head:
    #             head=cur.next
    #         elif prev and cur:
    #             prev.next=cur.next
    #         return head
    #     prev=cur
    #     cur=cur.next
    #    return head

       #approach 2: 1 pass
       """
       dummy -> 1 
       s
                f
       """
       dummy_node=ListNode(0,head)
       slow=dummy_node
       fast=dummy_node
       for i in range(n):
        fast=fast.next
    
       while fast and fast.next:
        slow=slow.next
        fast=fast.next
    
       slow.next=slow.next.next

       return dummy_node.next
        