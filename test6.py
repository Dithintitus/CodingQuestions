n=int(input("Enter:"))
x=0
while n!=0:
    if ((n%10)%2==0):
        x=x+1
    n=n//10

print(x)
