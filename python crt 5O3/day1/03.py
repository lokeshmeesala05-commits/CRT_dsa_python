#sum of all nums in linked list and count of even no.s
class Node:
    def __init__(self,u):
        self.data=u
        self.next=None

def display():
    t=head
    while(t!=None):
        print(t.data,end="->")
        t=t.next

def sum_all(head):
    t=head
    sm=0
    while(t!=None):
        sm+=t.data
        t=t.next
    print("total sum:",sm)    

def count_even_no(head):
    t=head
    cnt=0
    while(t!=None):
        if t.data%2==0:
            cnt+=1
        t=t.next
    print("even count:",cnt)        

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
sum_all(head)
count_even_no(head)