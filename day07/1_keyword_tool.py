
import utils
from collections import Counter
from pathlib import Path


# Store keywords
keywords = []


# 1. Enter keywords
def enter_keywords():
    global keywords

    user_input = input("\nEnter keywords separated by commas: ")

    if not user_input.strip():
        print("Error: Please enter at least one keyword.")
        return

    new_keywords = user_input.split(",")

    for keyword in new_keywords:
        if keyword.strip():
            keywords.append(keyword.strip())

    print("Keywords added successfully!")


# 2. Clean and remove duplicates
def clean_and_dedupe():
    global keywords

    if not keywords:
        print("No keywords available. Please enter keywords first.")
        return

    keywords = utils.clean_keywords(keywords)

    print("\nKeywords cleaned successfully!")
    print("Clean Keywords:", keywords)


# 3. Show word count and long-tail keywords
def show_word_count():
    if not keywords:
        print("No keywords available. Please enter keywords first.")
        return

    total_words = utils.word_count(" ".join(keywords))

    print("\nTotal Keywords:", len(keywords))
    print("Total Word Count:", total_words)

    long_tail = []

    for keyword in keywords:
        if len(keyword.split()) >= 3:
            long_tail.append(keyword)

    print("\nLong-tail Keywords:")

    if long_tail:
        for keyword in long_tail:
            print("-", keyword)
    else:
        print("No long-tail keywords found.")


# 4. Find top words
def find_top_words():
    if not keywords:
        print("No keywords available. Please enter keywords first.")
        return

    all_words = []

    for keyword in keywords:
        words = keyword.lower().split()
        all_words.extend(words)

    word_frequency = Counter(all_words)

    print("\nTop Words:")

    for word, count in word_frequency.most_common(5):
        print(f"{word} : {count}")


# 5. Save keywords to file
def save_keywords():
    if not keywords:
        print("No keywords available to save.")
        return

    file_path = Path(__file__).with_name("keywords.txt")

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            for keyword in keywords:
                file.write(keyword + "\n")

        print("\nKeywords saved successfully!")
        print("File:", file_path)

    except OSError as error:
        print("Error saving file:", error)


# 6. Main menu
def main():

    while True:

        print("\n========== KEYWORD TOOL ==========")
        print("1. Enter Keywords")
        print("2. Clean and Deduplicate")
        print("3. Show Word Count and Long-tail Keywords")
        print("4. Find Top Words")
        print("5. Save Keywords to keywords.txt")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            enter_keywords()

        elif choice == "2":
            clean_and_dedupe()

        elif choice == "3":
            show_word_count()

        elif choice == "4":
            find_top_words()

        elif choice == "5":
            save_keywords()

        elif choice == "6":
            print("\nThank you for using Keyword Tool!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 6.")


# Run program
if __name__ == "__main__":
    main()
