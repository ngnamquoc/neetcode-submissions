# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy_node=ListNode()
        cur=dummy_node
        cur1=head
        while cur1:
            if cur1.val!=val:
                cur.next=cur1
                cur=cur.next
            cur1=cur1.next
        cur.next=None
        return dummy_node.next
        #time: O(n), space: O(1)
        