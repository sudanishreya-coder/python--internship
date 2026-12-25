
import re


# 1. CTR
def ctr(clicks, impressions):
    """Calculate Click Through Rate."""
    if impressions <= 0:
        raise ValueError("Impressions cannot be zero or negative")
    if clicks < 0 or clicks > impressions:
        raise ValueError("Invalid clicks")

    return round((clicks / impressions) * 100, 2)


# 2. CPC
def cpc(spend, clicks):
    """Calculate Cost Per Click."""
    if clicks <= 0:
        raise ValueError("Clicks cannot be zero or negative")
    if spend < 0:
        raise ValueError("Spend cannot be negative")

    return round(spend / clicks, 2)


# 3. CPL
def cpl(spend, leads):
    """Calculate Cost Per Lead."""
    if leads <= 0:
        raise ValueError("Leads cannot be zero or negative")
    if spend < 0:
        raise ValueError("Spend cannot be negative")

    return round(spend / leads, 2)


# 4. ROI
def roi(revenue, cost):
    """Calculate Return on Investment."""
    if cost <= 0:
        raise ValueError("Cost cannot be zero or negative")
    if revenue < 0:
        raise ValueError("Revenue cannot be negative")

    return round(((revenue - cost) / cost) * 100, 2)


# 5. Slugify
def slugify(text):
    """Convert text into URL-friendly slug."""
    text = text.strip().lower()
    text = re.sub(r"\s+", "-", text)
    text = re.sub(r"[^a-z0-9-]", "", text)
    text = re.sub(r"-+", "-", text)

    return text.strip("-")


# 6. Clean Keywords
def clean_keywords(items):
    """Remove duplicate and empty keywords."""
    if not isinstance(items, list):
        raise TypeError("Input must be a list")

    cleaned = []

    for item in items:
        if not isinstance(item, str):
            raise TypeError("Keywords must be strings")

        item = item.strip().lower()

        if item and item not in cleaned:
            cleaned.append(item)

    return cleaned


# 7. Meta Title OK
def meta_title_ok(text):
    """Check meta title length."""
    if not isinstance(text, str):
        raise TypeError("Title must be a string")

    return 50 <= len(text.strip()) <= 60


# 8. Word Count
def word_count(text):
    """Count total words."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    return len(text.split())

# 9. Factorial
def factorial(n):
    """Calculate factorial of a number."""

    if n < 0:
        raise ValueError("Negative number not allowed")

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


# 10. Prime Number
def is_prime(n):
    """Check prime number."""

    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


# 11. Palindrome
def is_palindrome(text):
    """Check palindrome."""

    text = text.lower()

    return text == text[::-1]


# 12. Fibonacci
def fibonacci(n):
    """Generate Fibonacci series."""

    a, b = 0, 1
    result = []

    for i in range(n):
        result.append(a)
        a, b = b, a + b

    return result


# 13. Even or Odd
def even_odd(n):
    """Check even or odd."""

    if n % 2 == 0:
        return "Even"

    return "Odd"


# 14. Reverse String
def reverse_string(text):
    """Reverse a string."""

    return text[::-1]
