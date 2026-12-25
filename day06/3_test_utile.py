
import utils

# Test 1: CTR
assert utils.ctr(10, 1000) == 1.0

# Test 2: CPC
assert utils.cpc(500, 50) == 10.0

# Test 3: CPL
assert utils.cpl(1000, 20) == 50.0

# Test 4: ROI
assert utils.roi(15000, 10000) == 50.0

# Test 5: Slugify
assert utils.slugify("Hello World") == "hello-world"

# Test 6: Word Count
assert utils.word_count("Python is easy") == 3

# Test 7: Clean Keywords
assert utils.clean_keywords(
    ["Python", "SEO", "Python"]
) == ["python", "seo"]

# Test 8: Meta Title
assert utils.meta_title_ok(
    "Best Python Programming Course for Beginners Today"
) == True

# Test 9: Zero Clicks
assert utils.ctr(0, 100) == 0.0

# Test 10: Factorial
assert utils.factorial(5) == 120

# Test 11: Prime Number
assert utils.is_prime(7) == True

# Test 12: Palindrome
assert utils.is_palindrome("madam") == True

# Test 13: Fibonacci
assert utils.fibonacci(5) == [0, 1, 1, 2, 3]

# Test 14: Even or Odd
assert utils.even_odd(10) == "Even"

# Test 15: Reverse String
assert utils.reverse_string("Python") == "nohtyP"

print("All 15 tests passed successfully!")
