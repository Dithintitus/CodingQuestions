lst1=[5,7,6,8,2,3,1]
lst2=[6,4,7,3,5,4,1]
rlst=[]
for i in range(len(lst1)):
    rlst.append(lst1[i]+lst2[-1-i])
print(rlst)
