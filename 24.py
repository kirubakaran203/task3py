row=int(input("enter the number of row: "))
col=int(input("enter the number of column: "))
matrix=[]
for _ in range(row):
    li=list(map(int,input().split()))
    matrix.append(li)
m=0
s=0
for i in range(row):
    for j in range(col):
        if i==j:
            m=m+matrix[i][j]
        if i+j==row-1:
            s=s+matrix[i][j]
print(m,s)