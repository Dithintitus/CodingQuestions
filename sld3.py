lst=[7,6,8,5,4,1,5,1,6,6,8,9,5,6]
k=28
l=0
r=0
s=0
ma=0
while (r<len(lst)):
    s=s+lst[r]
    if (s>k):
        s-=lst[l] # to subtract that value 
        l=l+1
    if (s<=k):
        ma=max(ma,r-l+1)
    r+=1
print(ma)

