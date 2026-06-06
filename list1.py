a=[1,3,3,5,7,3,4,6,8,9,7,5,4,3,5,6,8,9]
odd=0
even=0
for i in a:
    if i%2==0:
        even=even+1
    else:
        odd=odd+1
print("Odd:",odd,"Even:",even)
