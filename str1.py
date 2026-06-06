

# ord to covert to ASCII and chr()  covert from ASCII to normal in python .st = "gj5m68iGHdn$we%4$mD2Fm"
# i.alnum() , i.isupper() , isdigit() ,islower()
lower = 0
upper = 0
digit = 0
spl = 0

for i in st:
    if (ord(i)>=97 and ord(i)<=122):
        lower+=1
    elif (ord(i)>=65 and ord(i)<=90):
        upper+=1
    elif (ord(i)>=48 and ord(i)<=57):
        digit+=1
    else:
        spl+=1
print("Lower:", lower, "Upper:", upper, "Digit:", digit, "Special Characters:", spl)

""""
st = "gj5m68iGHdn$we%4$mD2Fm"
lower = 0
upper = 0
digit = 0
spl = 0

for i in st:
    if i.isupper():
        upper += 1
    elif i.islower():
        lower += 1
    elif i.isdigit():
        digit += 1
    else:
        spl += 1

print("Lower:", lower, "Upper:", upper, "Digit:", digit, "Special Characters:", spl)


"""




