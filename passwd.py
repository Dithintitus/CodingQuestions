ch=input("Y to continue / N to Exit:")
flag_up=0
flag_lp=0
flag_ch=0
flag_num=0

while ch not in "Nn":
    ip=input("\nEnter Password:")
    
    if(len(ip)>=8):
        for i in ip:
            if i.isupper():
                flag_up=1
            if i.islower():
                flag_lp=1
            if i in '!@#$%^&*()_+`~':
                flag_ch=1
            if i in '1234567890':
                flag_num=1
    else:
        fill=8-(len(ip))
        print("\nMust need:",fill,"characters to be a vaild Password.")
        flag=0

    if flag_up and flag_lp and flag_ch and flag_num and flag!=0:
        print("\nValid")
    else:
        print("\nNot Valid")
    ch=input("\nY to continue / N to Exit:")

