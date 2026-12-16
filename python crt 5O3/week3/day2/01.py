#find no. of nodes in cycle
class Node:
    def __init__(self, x):
        self.data = x
        self.next = None

def cycle_length(head):
    f=head
    s=head
    while(f!=None and f.next!=None):
        f=f.next.next
        s=s.next
        if f==s:   
            cnt=1
            f=f.next
            while(f!=s):
                f=f.next
                cnt+=1
            return cnt   

if __name__ == "__main__":
    
    head = Node(25)
    head.next = Node(14)
    head.next.next = Node(19)
    head.next.next.next = Node(33)
    head.next.next.next.next = Node(10)
    
    head.next.next.next.next.next = head.next.next

    print(cycle_length(head))
