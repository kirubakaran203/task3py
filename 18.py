student={}
n=int(input("number of students:"))
for i in range(n):
    name=input()
    marks=list(map(int,input().split()))
    student[name]=marks
new={}
for i,j in  student.items():
    new[i]=sum(j)//len(j)
print(new)    
    