def check(s) -> str:
    x=[]
    for i in range(0,len(s)):
        if (s[i]=="#"):
            if len(x)==0:
                pass
            else:
                x.pop()
        else:
            x.append(s[i])
    return str(x)

s=input("Enter:")
t=input("Enter:")
x=check(s)
y=check(t)
if x==y:
    print("TRUE")
else:
    print("False")
