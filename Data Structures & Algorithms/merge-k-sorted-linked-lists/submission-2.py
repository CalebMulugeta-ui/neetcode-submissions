# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        head = ListNode(0)
        dummy = head
        newList = []
        for curr in lists:
            while curr:
                dummy.next = curr
                dummy = curr
                curr = curr.next
                newList.append(dummy.val)
                    
     
        sortL=sorted(newList)
        
        head2 = ListNode(0)
        dummy = head2
        for i in sortL:
            newNode = ListNode(i)
            dummy.next = newNode
            dummy = dummy.next
        
        return head2.next



                