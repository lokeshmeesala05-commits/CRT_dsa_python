#160. Intersection of Two Linked Lists
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        t1=headA
        t2=headB
        while t1!=t2:
            t1=t1.next
            t2=t2.next
            # if t1==t2:
            #     return t1
            if t1==None and t2!=None:
                t1=headB
            if t2==None and t1!=None:
                t2=headA
        return t1            