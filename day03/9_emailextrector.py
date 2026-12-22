text = input("enter  a paragraph:")

word = text.split()
for  word  in  word:
    if "@" in  word:
        print(word)