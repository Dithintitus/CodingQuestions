"""
ch=input("Enter:")
val=ord(ch)

outp=val-96
"""
inp=input('Enter:')
sp=0
for i in inp:
    if i.islower():
        outp=(ord(i))-96 
    elif i == " ":
        continue
    else:
        outp=(ord(i))-64

    print(outp,end=" ")
