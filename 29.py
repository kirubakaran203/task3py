n = int(input("Enter number of tuples: "))
lst = []

for _ in range(n):
    t = tuple(map(int, input().split()))
    lst.append(t)
    
dic={}
for i in lst:
    dic[i]=lst.count(i)
print(dic)