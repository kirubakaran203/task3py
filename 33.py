li=list(map(int,input().split()))
s=set(li)
if len(s)!=len(li):
    print("contain duplicate")
else:
    print("not duplicate")