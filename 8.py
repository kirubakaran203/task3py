li=list(map(int,input().split()))
for i in range(len(li)):
    k=1
    for j in range(i+1,len(li)):
        if li[i]<li[j]:
            k=0
            break
            
    if(k):
        print(li[i],"is greater than all elements to its right.")
    
   
    