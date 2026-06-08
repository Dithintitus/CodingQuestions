#Find the length of the longest sub string with non repeating characters
ip="abcdefgefcjgriemclssrfecsfgeeeeelkjgfdapoiuyrrewqhqwertyuiopasdfghjklzxcvbnm"
l=0
r=0
ma=0
dic={}
while(r<len(ip)):
    if ip[r] in dic and dic[ip[r]]>=l:
        l=dic[ip[r]]+1
    dic[ip[r]]=r 
    ma=max(ma,r-l+1)
    r+=1
print(ma)


"""
s = input()
d = {}
l = 0
r = 0
max_len = 0
while r<len(s):
    if s[r] in d and d[s[r]]>=l:
        l = d[s[r]]+1
    d[s[r]] = r
    max_len = max(max_len, r-l+1)
    r+=1
print(max_len)
"""
         
