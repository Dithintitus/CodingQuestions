# ip: 654378 op:how many prime numbers are there in the given numbers
#
n=int(input("Enter:"))
count=0
x=0
while n!=0:
    x=n%10
    if(x==2 or x==5 or x==3 or x==7):
        count=count+1
    n=n//10
print(count)
