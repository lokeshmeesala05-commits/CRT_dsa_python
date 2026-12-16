#142 linked list cycle 2
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        f=head
        s=head
        while f!=None and f.next!=None:
            f=f.next.next
            s=s.next
            if f==s:
                t=head
                while t!=f:
                    f=f.next
                    t=t.next
                return t  
