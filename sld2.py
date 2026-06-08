"""
l=[7,6,8,5,4,1,5,1,6,6,8,9,5,6]
k=28
s=0
max=0
count=0
for i in range(0,len(l)):
    s=0
    count=0
    for j in range(i,len(l)):
        if s<=k:
            s=s+l[j]
            count+=1
        else: 
            break
    if(max<count):
       max=count-1 we do this for the fact that in the last iteration at when eg is 26 the s<k , so it will go to the s will be 30 after the iteration. So one more count is added to it , so we are decrementing it.
print(max)
"""

#sliding above is brute force appoarch for this 


