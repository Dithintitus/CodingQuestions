lst=[4,7,5,9,3,4]
rlst=[]
for i in range(len(lst)):
    for j in range(len(lst)):
        rlst.append(((lst[i]*10)+lst[j]))
print(rlst,end=" ")
