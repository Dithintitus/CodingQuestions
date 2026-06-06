ip=input("Enter the encoded:")
op='' 
n=int(input("Enter decode val"))
for ch in ip:
    if(ch.isalpha()):
        if(ch.islower()):
            op+=chr((ord(ch)-n-97)%26+97)
        else:
            op+=chr((ord(ch)-n-65)%26+65)
    else:
        op+=ch
print(op)




