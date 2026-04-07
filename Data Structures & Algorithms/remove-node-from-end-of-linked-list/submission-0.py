# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(-1)  # handle edge case where both trailer and leader pointers points to head ListNode
        dummy.next = head
        trailer = dummy 
        leader = dummy

        if leader is None and trailer is None: 
            return head

        for _ in range(n):  
            leader = leader.next 

        while leader.next: 
            leader = leader.next
            trailer = trailer.next 

        trailer.next = trailer.next.next 


        return dummy.next