def majorityelement(s):
    n=len(s)
    d={}
    for i in range(len(s)):
        if s[i] in d:
            d[s[i]]+=1
        else:
            d[s[i]]=1
            
    for key,value in d.items():
        if value>n//2:
            return key

s=list(map(int,input().split()))
print(majorityelement(s))
   