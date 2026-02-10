n=int(input("enter the number of key value pair: "))
li=[]
new={}
for i in range(n):
    dic={}
    v1=input(f"name {i+1}: ")
    v2=input(f"mark {i+1}: ")
    v3=input(f"attendance {i+1}: ")
    dic["name"]=v1
    dic["marks"]=v2
    dic["attendance"]=v3
    li.append(dic)
for i in li:
    index=int(i["marks"])*0.7+int(i["attendance"])*0.3
    new[i["name"]]=index
print(new) 
    


    