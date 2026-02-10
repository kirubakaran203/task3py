l1=list(map(int,input().split()))
l2=list(map(int,input().split()))
l3=list(map(int,input().split()))
long=l1+l2+l3
seen=set()
print(long)
for _ in long:
    if _ in l1 and _ in l2 and _ in l3:
        seen.add(_)
for i in seen:
    print(i)