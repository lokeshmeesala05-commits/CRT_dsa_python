#19. Remove Nth Node From End of List
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        f=head
        s=head
        for _ in range(n):
            f=f.next
        if f==None:
            return head.next    
        while(f.next !=None):
            f=f.next
            s=s.next 
        s.next=s.next.next
        return head
