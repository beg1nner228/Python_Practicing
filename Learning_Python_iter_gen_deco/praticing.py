import json
from collections import Counter
from collections.abc import Callable
from typing import Dict, Generator


# DIFF: EASY TASK 1

# TASK 1.1

def even_numbers(limit):
    while True:
        for i in range(0, limit + 1, 2):
                yield i
        return False


nums = even_numbers(14)

for num in nums:
    print(num)


# TASK 1.2

def fibonacci():
    a, b = 0, 1
    limit = 10
    yield a
    yield b
    while limit > 0:
        limit -= 1
        a, b = b, a + b
        yield b


fibonacci_numbers = fibonacci()
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))
print(next(fibonacci_numbers))

# TASK 1.3

def read_large_file(path):
    with open(path, 'r') as f:
        for line in f:
            if line != "\n":
                yield line

        return


test_path = read_large_file('test')
print(next(test_path))
print(next(test_path))
print(next(test_path))
print(next(test_path))
print(next(test_path))

# TASK 1.4

def num_generator():
    for i in range (0, 101):
        yield i

def odd_filter(gen_num):
    for num in gen_num:
        if num % 3 == 0:
            yield num

def square_numbers(odd_numbers):
    for odd_num in odd_numbers:
        yield odd_num ** 2

numbers = num_generator()
odd_numbers = odd_filter(numbers)
squares = square_numbers(odd_numbers)
print(list(squares))



# TASK 1.5


def strings_generator() -> Generator[str, None, None]:
    strings = ["Hello", "World", "Python", "is", "awesome", "awesome", "awesome"]
    for string in strings:
        yield string

def repeatable_words(words_gen: Generator[str, None, None]) -> Dict[str, int]:
    counts = Counter(words_gen)

    return {word: count for word, count in counts.items() if count > 1}


strings = strings_generator()
result = repeatable_words(strings)
print(result)


# DIFF: NORMAL TASK 2

# TASK 2.1


def logger(func: Callable[[], None]) -> Callable[[], None]:
    def wrapper(*args, **kwargs):
        print(func.__name__, args, kwargs)
        return func(*args, **kwargs)
    return wrapper


@logger
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"


print(greet("Alice"))
print(greet("Bob", greeting="Hi"))



def repeat_3(func: Callable[[], None]) -> Callable[[], None]:
    def wrapper(*args, **kwargs):
        for _ in range(3):
            func(*args, **kwargs)
    return wrapper


@repeat_3
def say_hello(name: str) -> None:
    print(f"Hello, {name}!")


say_hello("Alice")

# TASK 2.2

def validate_positive(func: Callable[[int], int]) -> Callable[[int], int]:
    def wrapper(*args, **kwargs):
        if not all(arg > 0 for arg in args if isinstance(arg, (int, float))):
            raise ValueError("All arguments must be positive integers.")
        else:
            print("Validation was successful!")
        return func(*args, **kwargs)
    return wrapper



def corb_price(corb):
    return sum(item["price"] * item["qty"] for item in corb)


def expensive_price(corb):
    return max(corb, key=lambda item: item["price"])


def sort_items(items):
    return [f"{item["name"]}: {item["price"] * item["qty"]} CHF" for item in sorted(items, key=lambda x: x["price"] * x["qty"], reverse=True)]

@validate_positive
def apply_discount(items, discount):
    return [
        {**item, "price": round(item["price"] * (1 - discount), 2)}
        if item["price"] > 50 else item
        for item in items
    ]


cart = [
    {"name": "Laptop", "price": 1200, "qty": 1},
    {"name": "Maus", "price": 25, "qty": 2},
    {"name": "Tastatur", "price": 80, "qty": 1},
    {"name": "Monitor", "price": 300, "qty": 2},
    {"name": "USB-Kabel", "price": 10, "qty": 3},
]


sum_of_prices = corb_price(cart)
expensive_items = expensive_price(cart)
sorted_items_by_price = sort_items(cart)
discount_20 = apply_discount(cart, 0.2)

# TASK 2.3



def cache_result(func):
    cache = {(5, 7): 35}                          # внутри декоратора, не глобально!
    def wrapper(*args):
        print(args)
        if args in cache:
            print("Found in cache!")
            return cache[args]
        res = func(*args)
        cache[args] = res
        print(cache)
        return res
    return wrapper



@cache_result
def multiplication(a, b):
    return a * b


multiplicativenumbers = multiplication(5, 7)
print(multiplicativenumbers)


































