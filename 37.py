s=input()
p=s.split(" ")
dic={}
for i in p:
    dic[len(i)]=i
print(dic)