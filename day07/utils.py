def clean_keywords(items):
    cleaned = []

    for item in items:
        item = item.strip().lower()

        if item and item not in cleaned:
            cleaned.append(item)

    return cleaned


def word_count(text):
    return len(text.split())


def factorial(n):
    if n < 0:
        raise ValueError("Negative number not allowed")

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result