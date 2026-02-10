s=set(input().split())
p=set(input().split())
s.symmetric_difference_update(p)
print(s)