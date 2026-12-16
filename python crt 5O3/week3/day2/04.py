#21: merge two sorted linked lists

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        t1=list1
        t2=list2
        if t1==None :
            return t2
        if t1!=None :
            return t1  

        if t1.val<=t2.val:
            l=t1
            new_head=l
            t1=t1.next
        else:
            l=t2
            new_head=l
            t2=t2.next    

        while t1!=None and t2!=None:
            if t1.val<=t2.val:
                l.next=t1
                l=l.next
                t1=t1.next
            else:
                l.next=t2
                l=l.next
                t2=t2.next 

        while t1!=None:
            l.next=t1
          
        while t2!=None:
            l.next=t2
          
        return new_head                  
