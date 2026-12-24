# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import math
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        1.brute force
        2. slow, fast pointers
        """
        #approach 1: 
        # counter1=0
        # counter2=0
        # cur=head
        # target_count=0
        # while cur:
        #     counter1+=1
        #     cur=cur.next
        # if counter1%2==0:
        #     target_count=counter1//2+1
        # else:
        #     target_count=math.ceil(counter1/2)
        # cur=head
        # while cur:
        #     counter2+=1
        #     if counter2==target_count:
        #         return cur
        #     cur=cur.next

        #approach 2: slow,fast pointers
        slow=head
        fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        return slow
        #time: O(n), space: O(1)
        