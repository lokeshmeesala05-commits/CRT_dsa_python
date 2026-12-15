#access middle data
class Node:
    def __init__(self,u):
        self.data=u
        self.next=None

def display():
    t=head
    while(t!=None):
        print(t.data,end="->")
        t=t.next

# def mid(head):
#     t=head
#     c=0
#     while(t!=None):
#         c=c+1
#         t=t.next
#     c=c//2
#     t=head
#     for i in range(c):
#         t=t.next
#     print("mid:",t.data)    

def mid(head):
    f=head
    s=head
    while f!=None and f.next!=None:
        f=f.next.next
        s=s.next
    print("middle:",s.data) 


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
print()

display()
mid(head)