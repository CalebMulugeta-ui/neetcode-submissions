# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        valL1 = ''
        curr = l1
        while curr:
            valL1 += str(curr.val)
            curr = curr.next
        rev1=valL1[::-1]

        valL2 = ''
        curr2 = l2
        while curr2:
            valL2 += str(curr2.val)
            curr2 = curr2.next
        rev2=valL2[::-1]

        finalV = int(rev1) + int(rev2)
        s = str(finalV)

        dummy = ListNode(0)
        tail = dummy
        for i in range(len(s)-1,-1,-1):
            tail.next = ListNode(int(s[i]))
            tail = tail.next
        
        return dummy.next

        
        


        