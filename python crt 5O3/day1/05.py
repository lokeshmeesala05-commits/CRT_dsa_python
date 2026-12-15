#print kth last node of the single linked list

class Node:
    def __init__(self,u):
        self.data=u
        self.next=None

def display():
    t=head
    while(t!=None):
        print(t.data,end="->")
        t=t.next

def find_lastk(head,k):
    f=head
    s=head
    for i in range(k):
        f=f.next
        print(f.data)
    while(f!=None):
        f=f.next
        s=s.next
    print("last k:",s.data)


def insert(head,x):
    t=head
    while(t.next!=None):
        t=t.next
    t.next=Node(x)

head=Node(10)
insert(head,20)  
insert(head,30)
insert(head,40)
insert(head,50)

display()
print()
k=int(input("enter k:"))
find_lastk(head,k)