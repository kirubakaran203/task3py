s=input()
se=set(x for x in s if x!=" "and s.count(x)<=1)
print(se)