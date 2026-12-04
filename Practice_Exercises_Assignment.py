
# Exercise 2.3 (Intermediate): Filter and Sort

words = ["kiwi", "fig", "banana", "plum", "apple"]

# TODO 1: Use filter and a lambda to keep words with more than 4 letters.
long_words = list(filter(lambda word: len(word) > 4, words))
print("Exercise 2.3 - Long words:", long_words)
# Expected: ['banana', 'apple']

# TODO 2: Use sorted() with key=lambda to order words by length.
by_length = sorted(words, key=lambda word: len(word))
print("Exercise 2.3 - Words by length:", by_length)
# Expected: ['fig', 'kiwi', 'plum', 'apple', 'banana']

# Exercise 2.4 (Intermediate): Make an Object Callable

class Adder:
    def __init__(self, amount):
        self.amount = amount

    # Make instances callable and add amount to the supplied value.
    def __call__(self, value):
        return value + self.amount


add_ten = Adder(10)
print("Exercise 2.4 - Result:", add_ten(5))
# Expected: 15
print("Exercise 2.4 - Is callable:", callable(add_ten))
# Expected: True

# Exercise 3.1 (Beginner): Add the Missing Line

def count_up_to(n):
    """Yield 1, 2, 3, ... up to n."""
    i = 1
    while i <= n:
        yield i
        i += 1


print("Exercise 3.1 - Generator as a list:", list(count_up_to(3)))
# Expected: [1, 2, 3]

gen = count_up_to(2)
print("Exercise 3.1 - First value:", next(gen))
# Expected: 1
print("Exercise 3.1 - Second value:", next(gen))
# Expected: 2

# Exercise 3.2 (Beginner): From List to Generator

# Parentheses make this a generator expression instead of a list.
squares = (x * x for x in range(5))

print("Exercise 3.2 - First value:", next(squares))
# Expected: 0
print("Exercise 3.2 - Second value:", next(squares))
# Expected: 1
print("Exercise 3.2 - Remaining values:", list(squares))
# Expected: [4, 9, 16]

# Exercise 4.1 (Beginner): Any Number of Arguments

def total(*numbers):
    """Return the sum of all the arguments."""
    return sum(numbers)


print("Exercise 4.1 - Total:", total(1, 2, 3))
# Expected: 6
print("Exercise 4.1 - Empty total:", total())
# Expected: 0

prices = [5, 10, 15]
# The * operator unpacks the list into separate positional arguments.
result = total(*prices)
print("Exercise 4.1 - Unpacked prices:", result)
# Expected: 30

# Exercise 4.2 (Beginner): Unpack a Dictionary into a Call

def describe(name, age):
    return f"{name} is {age}"


person = {"name": "Ada", "age": 36}

# The ** operator unpacks dictionary entries as keyword arguments.
result = describe(**person)
print("Exercise 4.2 - Description:", result)
# Expected: Ada is 36
