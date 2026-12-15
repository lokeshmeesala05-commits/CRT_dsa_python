#141. Linked List Cycle
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        f=head
        s=head
        while f!=None and f.next!=None:
            f=f.next.next
            s=s.next
            if f==s:
                return True
        return False