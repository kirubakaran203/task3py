li=list(map(int,input().split()))
c=list(map(int,input().split()))
f=0
t=li+li
if len(li)!=len(c):
    print("not cyclic rotation")
else:
    for i in range(len(li)):
        if t[i:i+len(li)]==c:
            f=1
            break
    if(f):
        print("cyclic rotation")
    else:
        print("not a cyclic rotation")