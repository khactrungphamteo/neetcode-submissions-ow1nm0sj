# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        numA_set = set()
        numB_set = set() 

        current = headA
        while current is not None: 
            numA_set.add(current)
            current = current.next

        current = headB 
        while current: 
            if current in numA_set: 
                return current

            current = current.next

        return None


        