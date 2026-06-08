l=[7,6,8,5,4,5,6,6,8,9,5,6]
k=4
st=0
s=0
for i in range(k):
    s=s+l[i]
ma=s
st=0
for i in range(k,len(l)):
    s=s+l[i]-l[i-k]
    if (s>ma):
        ma=s
        st=i-k+1
        
print(ma,l[st:st+k])


