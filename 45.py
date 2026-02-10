required = {
    "Python": 0.4,
    "SQL": 0.3,
    "ML": 0.3
}

candidate = {
    "Python": 8,
    "SQL": 6,
    "Java": 7
}

score = 0

for skill in required:
    if skill in candidate:
        score += required[skill] * candidate[skill]

print("Match Score:", score)
