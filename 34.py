s = input().lower()
print("Pangram" if len(set(c for c in s if c.isalpha())) == 26 else "Not Pangram")
