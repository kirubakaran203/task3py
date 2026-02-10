n = int(input("Enter number of tuples: "))

pairs = []
for _ in range(n):
    a, b = map(int, input().split())
    pairs.append((a, b))

seen = set()
unique = []

for a, b in pairs:
    t = tuple(sorted((a, b)))
    seen.add(t)
    

print("Unique tuple pairs:", list(seen))
