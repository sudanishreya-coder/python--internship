import string

paragraph = input("Enter a paragraph: ")

words = paragraph.lower().translate(
    str.maketrans("", "", string.punctuation)
).split()

common_words = ["the", "is", "a", "and", "to", "of", "in"]

frequency = {}

for word in words:
    if word not in common_words:
        frequency[word] = frequency.get(word, 0) + 1

sorted_words = sorted(
    frequency.items(),
    key=lambda x: x[1],
    reverse=True
)

print("\nTop 10 Keywords:")

for word, count in sorted_words[:10]:
    print(word, ":", count)