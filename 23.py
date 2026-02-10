li = list(map(int, input().split()))
rm=list(map(int, input().split()))
for i in rm:
    if i in li:
        li.remove(i)
print(li)