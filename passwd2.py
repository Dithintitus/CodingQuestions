s=input("\nEnter Password:")
lower=0
upper=0
dig=0
special=0
for i in s:
    if i.islower():
        lower = 1
    elif i.isupper():
        upper = 1
    elif i.isdigit():
        dig = 1
    else:
        special = 1
x=0
if lower==0:
    x+=1
if upper==0:
    x+=1
if dig==0:
    x+=1
if special==0:
    x+=1
if len(s)<8:
    if(8-len(s))>x:
        x=8-len(s)
print("\nNeed",x,"characters.")
if x==0:
    print("\nVALID Password")
else:
    print("\nINVALID Password")
