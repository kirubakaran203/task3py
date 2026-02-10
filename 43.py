records = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"},
    {"id": 1, "name": "A"},
    {"name": "B", "id": 2}
]

seen = set()
duplicates = []

for r in records:
    record_tuple = tuple(sorted(r.items()))
    print( record_tuple)
    if record_tuple in seen:
        duplicates.append(r)
    else:
        seen.add(record_tuple)

print("Duplicate Records:", duplicates)
