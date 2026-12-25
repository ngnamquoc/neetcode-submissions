# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    """
    Approach 1: reverse the 2 linkedlists; iterate 2 linkedlists, then extract val as strings (e.g. "342", "465" ) -> convert to int and calculate sum; then convert back to string 807 -> "807" -> set a pointer at last char, then rebuild a new linkedlist -> return that list
    """
    def reverseLinkedList(self,head:ListNode) ->ListNode:
        cur=head
        prev=None
        while cur:
            next=cur.next
            if cur==head:
                cur.next=None
            else:
                cur.next=prev
            prev=cur
            cur=next
        return prev
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    #reverse
        l1=self.reverseLinkedList(l1)
        l2=self.reverseLinkedList(l2)
        string1=""
        string2=""
        cur1=l1
        cur2=l2
        while cur1:
            string1+=str(cur1.val)
            cur1=cur1.next
        while cur2:
            string2+=str(cur2.val)
            cur2=cur2.next
        sum_val=int(string1)+int(string2)
        sum_string=str(sum_val)
        dummy=ListNode()
        cur=dummy
        for char in reversed(sum_string):
            cur.next=ListNode(int(char))
            cur=cur.next
        return dummy.next
        