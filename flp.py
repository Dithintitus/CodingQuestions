n=int(input("Enter the divident:"))
k = int(input("Enter the divisor:"))
st =''
num=n
while(num!=0):
    r=num%k
    if(r>=0 and r<=9):
        st+=str(r)
    else:
        st+=chr(65+(r-10))
    num = num//k
print(st[::-1])
