#reverse the single linked list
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
