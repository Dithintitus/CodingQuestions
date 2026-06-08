l=[1,6,9,5,3,7,0,6,3,6,8,5,3,6,7]
k=4
s=0
for i in range(k):
    s=s+l[i]
ma=s 
for i in range(k,len(l))
    s=s+l[i]-l[i-k]
    if(s>ma):
        ma=s
# sliding window
print(ma)
