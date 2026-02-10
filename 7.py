rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i+1}: ").split()))
    matrix.append(row)
li=[]
for i in range(rows):
    for j in range(cols):
        li.append(matrix[i][j])
print(li)