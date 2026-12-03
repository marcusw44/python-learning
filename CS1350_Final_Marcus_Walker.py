
import re

# Problem 1 - Word Counter
def word_count(text):
    counts = {}

    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1

    return counts


# Problem 2 - Playlist Comparison
def compare_playlists(a, b):
    set_a = set(a)
    set_b = set(b)

    return {
        "both": sorted(set_a & set_b),
        "only_a": sorted(set_a - set_b),
        "only_b": sorted(set_b - set_a)
    }


# Problem 3 - Phone Number Finder
def find_phone_numbers(text):
    return re.findall(r"\b\d{3}-\d{3}-\d{4}\b", text)


# Problem 5 - Sum of Digits
def sum_digits(n):
    # Base case
    if n == 0:
        return 0

    return (n % 10) + sum_digits(n // 10)


# TESTS

print("Problem 1:")
print(word_count("The cat and the hat and THE bat"))
print(word_count(""))

print("\nProblem 2:")
a = ["Yesterday", "Imagine", "Hello", "Imagine"]
b = ["Hello", "Respect", "Yesterday", "Jolene"]
print(compare_playlists(a, b))

print("\nProblem 3:")
text = """
Call 303-555-1234 or 720-555-9876 after 5pm.
Office ext. 4521, old fax 303-555-12.
"""
print(find_phone_numbers(text))
print(find_phone_numbers("no numbers here"))

print("\nProblem 5:")
print(sum_digits(1234))
print(sum_digits(9045))
print(sum_digits(7))
print(sum_digits(0))
