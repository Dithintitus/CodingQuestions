# ip:3722  op: H:1 M:2 S:2
#

input=int(input("Enter the seconds:"))
h=input//3600  # here we get how many hours are there , the quotient is the number of hours are here
r_sec=input%3600 # here the remaining seconds from removing the hours are stored
m= r_sec//60 # here we get how many miniutes are there , the quotient is the number of miniutes are there
r_sec=r_sec%60 # the remaining seconds are stored after the hours and miniutes are removed 


print("H:",h)
print("M:",m)
print("S:",r_sec)
