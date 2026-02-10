students = [
    {"name": "A", "department": "CSE", "marks": 85},
    {"name": "B", "department": "ECE", "marks": 90},
    {"name": "C", "department": "CSE", "marks": 92},
    {"name": "D", "department": "ECE", "marks": 88},
    {"name": "E", "department": "MECH", "marks": 80}
]
new=sorted(students,key=lambda x:x["marks"],reverse=True)
anew={}
for i in new:
    if i["department"] not in anew:
        anew[i["department"]]=i
print(anew)
    