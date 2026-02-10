s=input().split()
li=[(s[i],s[i+1]) for i in range(len(s)-1)]
dic={}
for i in li:
    dic[i]=li.count(i)
print(dic)
    
    