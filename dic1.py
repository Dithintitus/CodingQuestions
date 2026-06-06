nums=[1,2,3,2,3,4,5,3,4,5,6,4,6,7,8,5,3,5,6]
dic={}
for i in nums:
    if (i not in dic):
        dic[i]=1  
    else:
        dic[i]=dic[i]+1  # frequecy in dictionary
for i in dic:
    print(i," has been appeared :",dic[i],"time")
        
