a=[1,3,3,5,7,3,4,6,8,9,7,5,4,3,5,6,8,9]
max=a[0]
smax=a[0]
for i in range(len(a)):
    if a[i]>max:
        smax=max
        max=a[i]
    elif (a[i]>smax and i!=max):
        smax=a[i]
print("MAX:",max,"Second MAX:",smax)

#greedy algorithm
