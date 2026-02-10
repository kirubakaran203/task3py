# Input expected vocabulary
expected_vocab = set(input("Enter expected vocabulary words: ").lower().split())

# Input number of documents
n = int(input("Enter number of documents: "))

documents = []
for i in range(n):
    documents.append(input(f"Enter document {i+1}: ").lower())

# Combine all documents into one text
all_text = " ".join(documents)

# Find covered words
covered = set()
for word in expected_vocab:
    if word in all_text:
        covered.add(word)

# Find missing words
missing_words = expected_vocab - covered

# Calculate percentage
coverage_percentage = (len(covered) / len(expected_vocab)) * 100

# Output
print("\nVocabulary Coverage Results")
print("Covered words:", covered)
print("Missing words:", missing_words)
print("Coverage percentage:", coverage_percentage, "%")
