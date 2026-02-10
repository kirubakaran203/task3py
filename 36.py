d1 = {'a': 2, 'b': 3}
d2 = {'a': 4, 'b': 1}

result = {}

for k in d1:
    result[k] = d1[k] + d2[k]

print(result)
