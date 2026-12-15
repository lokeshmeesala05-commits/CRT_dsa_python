#creation of linked list
class Node:
    def __init__(self,u):
        self.data=u
        self.next=None

def display():
    t=head
    while(t!=None):
        print(t.data,end="->")
        t=t.next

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