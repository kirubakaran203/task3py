li=list(map(int,input().split()))
k=int(input())
c=0
for i in range(len(li)):
    for j in range(len(li)):
        if li[i]+li[j]==k and i<j:
            c+=1
print(c)