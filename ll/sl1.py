class node:
    def __init__(self,u):
        self.data=u 
        self.next=None
    
def display(head):
    t=head 
    while(t!=None):
        print(t.data)
        t=t.next
    

def insert(x,head):
    t=head
    while(t.next!=None):
        t=t.next
    t.next=node(x)

def sum_ll(head):
    s=0
    t=head
    while(t!=None):
        s+=t.data
        t=t.next
    return s 
def middle(count,head):
    t=head
    c=count//2
    for i in range(0,c):
        t=t.next 
    return t.data

def thlast(k,head):
    f=s=p=head
    for i in range(k):
        f=f.next
    while(f.next!=None):
        p=s
        f=f.next
        s=s.next
    p.next=s.next
"""
for to delete the kth element:
:
 p=head
 while(f!=None):
    p=s 
    s=s.next
    f=f.next
"""



n=int(input("Enter number of nodes:"))
t=0
c=0
for i in range(n):
    if i==0:
        x=int(input("Enter 1st element:"))
        t=node(x)
        head=t 
        c+=1
    else:
        x=int(input("Enter the element:"))
        t.next=node(x)
        t=t.next
        c+=1

x=int(input("Enter new element:"))
insert(x,head)
display(head)
print("The Sum of all elements in the Linked List :",sum_ll(head))
print("The middle element is:",middle(c,head))
k=int(input("Enter which place to remove:"))
print("The",k," last element is removed.",thlast(k,head))
display(head)



