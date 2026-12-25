#graph traversals
class Node:
    def __init__(self,u):
        self.data=u
        self.left=None
        self.right=None

def inorder(root):
    if root==None:
        return 
    inorder(root.left)
    print(root.data,end=" ")
    inorder(root.right)

def sum_all(root):
    if root==None:
        return 0
    return sum_all(root.left)+root.data+sum_all(root.right)

def sum_all_even(root):
    if root==None:
            return 0
    if (root.data)%2==0:
        data=root.data   
    else:
        data=0     
    return data+sum_all_even(root.left)+sum_all_even(root.right)
# def sum_all_even(root):
#     if root==None:
#         return 0
#     if (root.data)%2==0:
#         return root.data+sum_all_even(root.left)+sum_all_even(root.right)   
#     else:
#         return sum_all_even(root.left)+sum_all_even(root.right)

def height(root):
    if root==None:
        return -1
    return 1+max(height(root.left),height(root.right))

root=Node(10)
root.left=Node(5)
root.right=Node(15)
root.left.left=Node(2)
root.left.right=Node(7)
root.right.left=Node(13)
root.right.right=Node(20)

inorder(root)
print()
print(sum_all(root))
print(sum_all_even(root))
print(height(root))
