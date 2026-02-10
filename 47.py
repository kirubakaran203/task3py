n=int(input("no of strength:"))
li=[]
for i in range(n):
    name=input()
    score=int(input())
    li.append((name,score))
print(li)
new=sorted(li,key=lambda x:x[1],reverse=True)
j=1
print(new[0][1], "rank :", j)

for i in range(1, n):
    if new[i][1] != new[i-1][1]:
        j += 1
    print(new[i][1], "rank :", j)