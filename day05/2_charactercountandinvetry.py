# Character Count
text = "hello"
count = {}

for ch in text:
    count[ch] = count.get(ch, 0) + 1

print("Character Count:", count)

# Merge Two Dictionaries
dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}

merged = {**dict1, **dict2}

print("Merged Dictionary:", merged)

# Invert Dictionary
original = {"A": 1, "B": 2, "C": 3}

inverted = {}

for key, value in original.items():
    inverted[value] = key

print("Inverted Dictionary:", inverted)