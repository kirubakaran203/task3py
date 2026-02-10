row=int(input("enter the number of row: "))
col=int(input("enter the number of column: "))
matrix=[]
unique=1
for _ in range(row):
    li=list(map(int,input().split()))
    s=set(li)
    if len(s)!=col:
        unique=0
    matrix.append(li)
if(not unique):
    print("not unique")
else:
    print("unique")