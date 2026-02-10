rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i+1}: ").split()))
    matrix.append(row)

col_sum = [0] * cols

for i in range(rows):
    for j in range(cols):
        col_sum[j] += matrix[i][j]

print("Column-wise sum:", col_sum)
