st="aaaabccccc"
ch=st[0]
count=0
op=""
for i in range(len(st)):
    if ch==st[i]:
        count+=1
    else:
        op=op+ch+str(count)
        ch=st[i]
        count=1
op=op+ch+str(count)
if (len(op)>=len(st)):
    print(st)
else:
    print(op)

