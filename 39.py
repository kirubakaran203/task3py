l=list(map(int,input().split()))
k=int(input())
dic={}
for i in l:
    if i not in dic:
        dic[i]=l.count(i)
new=sorted(dic.items(),key=lambda x:x[1],reverse=True)
for i in range(k):
    print(new[i][0])