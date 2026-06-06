lst=[4,7,5,9,3,4,2,9,3,8,1]
current=0
rlst=[]
for i in range(len(lst)):
    rlst.append((lst[i]+current))
    current=rlst[i]
print(rlst)
