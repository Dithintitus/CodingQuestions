"""
    
"""
lt=[1,2,3,4,4,4,4,5,6,7,7,7,8,9]
x=4
l=0
res=-1
r=len(lt)-1
flag=0
while(r>=l):
    m=(r+l)//2
    print(m)
    print(l)
    print(r )
    if lt[m] == x:
        res=m 
        l=m+1
    elif x <lt[m]:
        r=m-1
    else:
        l=m+1
    print("K")
    
if res:
    print("Element found at position:",res)
else:
    print("Element not found")
