text=input("enter a sentence:")
count = 0
for ch in text.lower():
    if ch  in text.lower():
        count=count+1
        print("Total vowel:",count)