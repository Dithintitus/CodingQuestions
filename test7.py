import math
n=int(input("Enter:"))
s=0
while n!=0:
    s=s+((n%10)**math.log(n))
    n=n//10
print(s)
