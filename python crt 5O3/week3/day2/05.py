# 92: reverse linked list 2: 
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        p=None
        c=head
        while c!=None:
            n=c.next
            c.next=p
            p=c
            c=n
        return p 

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        
        new_head = self.reverseList(head.next)
        head.next.next = head  # Make the next node point back to current
        head.next = None       # Break the old forward link

        return new_head  
