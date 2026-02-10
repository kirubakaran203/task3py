a=0
d=0
sp=0
st=input()
for i in st:
    if i.isalpha():
        a+=1
    elif i.isdigit():
        d+=1
    else:
        sp+=1
di={"alphabets":a,"digits":d,"special_characters":sp}
print(di)