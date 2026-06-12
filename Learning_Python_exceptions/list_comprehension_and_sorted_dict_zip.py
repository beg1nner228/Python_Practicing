# Some examples of  list comprehension in Python
from os.path import split

# [x for x in range(5)]
# Результат: [0, 1, 2, 3, 4]
# Читается так: «возьми каждый x из range(5) и положи его в список». Это то же самое, что обычный цикл:

# result = []
# for x in range(5):
#     result.append(x)

# [выражение for элемент in итерируемое if условие]

# 1. Выражение — что делаем с элементом
# [x * 2 for x in range(5)]        # [0, 2, 4, 6, 8]
#
# # 2. Условие (фильтр) — какие элементы берём
# [x for x in range(10) if x % 2 == 0]   # [0, 2, 4, 6, 8]
#
# # 3. Можно комбинировать
# [x ** 2 for x in range(10) if x > 5]   # [36, 49, 64, 81]

# words = ["python", "java", "go"]
# [w.upper() for w in words]           # ['PYTHON', 'JAVA', 'GO']
# [len(w) for w in words]              # [6, 4, 2]
# [w for w in words if len(w) > 3]     # ['python', 'java']



# DIFF: EASY TASKS 1
# TASK 1.1

square_list = [x ** 2 for x in range(1, 10)]
print(square_list)

square_list2 = []

for x in square_list:
    square_list2.append(x ** 2)
    print(square_list2)


# TASK 1.2

list_to_filter = [3, -1, 7, -5, 2, -8]
print([x for x in list_to_filter if x > 0])

# TASK 1.3

word_to_upper = "Programmieren"
print([x.upper() for x in word_to_upper])


# TASK DIFF: NORMAL 2

# TASK 2.1

fruits_list = ["apfel", "birne", "kiwi", "banane"]
print([x.capitalize() for x in fruits_list])

# TASK 2.2

nums = [x for x in range(1, 30) if x % 3 == 0 and x % 6 != 0]
print(nums)

# TASK 2.3

temps = [22.5, 18.3, 25.1, 19.8]
print([x * 9/5 + 32 for x in temps])


# TASK DIFF: HARD 3

# TASK 3.1

names = ["anna", "BOB", "Clara", "dave"]
print([x.capitalize() for x in names])
square_table = [(x, x ** 2) for x in range(1, 10)]
print(square_table)
string1 = "Hello World Python"
print([len(x) for x in string1.split()])
list3 = ["even" if x % 2 == 0 else x for x in range(1, 100)]

print(list3)


# TASK DIFF: HARDER 4

# TASK 4.1

def average_grade(grades) -> dict[str, float]:
    average = {key: round(sum(value) / len(value), 2) for key, value in grades.items()}
    return average

students = {
    "Anna": [4, 5, 5, 3, 4],
    "Bob": [2, 3, 3, 4, 2],
    "Clara": [5, 5, 5, 4, 5],
    "Dave": [3, 4, 3, 3, 4],
}

test = average_grade(students)
print(test)
print({k: v for k,v in test.items() if v >= 4})
print([name for name, grade in test.items() if grade >= 4])
who_passed = [f"{name}: {grade} - { 'bestanden' if grade >= 3 else 'durchgefallen' }" for name, grade in test.items()]
print(who_passed)
best_average = max(test.values())
best_students = [name for name, grade in test.items() if grade == best_average]
print(f"Beste Durchschnittsnote: {best_average}, Schüler: {', '.join(best_students)}")

# TASK 4.2

def count_words(string) -> int:
    print(string.split())
    return len(string.split())


def all_words(string) -> set[str]:
    return set(string.split())


def longer_then_6(string) -> list[str]:
    return sorted(set(word.lower() for word in string.split() if len(word) > 6))


def repeatable_words(string) -> [dict[str, int]]:
    words_to_count = string.split()
    return {word: words_to_count.count(word) for word in set(words_to_count) if words_to_count.count(word) > 1}


def find_longest_word(string) -> str:
    return {max(set(string.split()), key=len)}


text = """Python ist eine Programmiersprache die einfach zu lernen ist
Viele Entwickler nutzen Python für Webentwicklung Datenanalyse und Automatisierung
Python wurde 1991 veröffentlicht und ist heute sehr populär"""

text_length = count_words(text)
words = all_words(text)
words_longer_than_6 = longer_then_6(text)
words_repeatable = repeatable_words(text)
longest_word = find_longest_word(text)

print("\n>" ,text_length, "\n>",words, "\n>",words_longer_than_6, "\n>",words_repeatable, "\n>",longest_word)


# TASK 4.3

def corb_price(corb):
    return sum(item["price"] * item["qty"] for item in corb)


def expensive_price(corb):
    return max(corb, key=lambda item: item["price"])


def sort_items(items):
    return [f"{item["name"]}: {item["price"] * item["qty"]} CHF" for item in sorted(items, key=lambda x: x["price"] * x["qty"], reverse=True)]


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
discount_55 = apply_discount(cart, 0.55)
discount_30 = apply_discount(cart, 0.30)

for item in sorted_items_by_price:
    print(item)

print("\n>",sum_of_prices,"\n>",expensive_items, "\n>", sorted_items_by_price, "\n>",
      discount_20, "\n>", discount_55, "\n>", discount_30, "\n")


def get_emails(n: list[str], d: list[str]) -> list[str]:
    return [(f"{name.lower()}@{domain}") for name, domain in zip(n, d)]


def mask_email(email: str) -> str:
    name, domain = email.split("@")
    return f"{name[:2]}***@{domain}"


def name_validation(user_names: list[str], user_emails: list[str]) -> list[tuple[str, str]]:
    return [(email, "invalid") if any(c.isdigit() for c in name) else (email, "valid") for name, email in zip(user_names, user_emails)]


def filter_by_address(user_emails: list[str]) -> list[tuple[str, str]]:
    return [(email, "gmail") if email.split('@')[1] == "gmail.com" else (email, email.split("@")[1]) for email in user_emails ]


names = ["anna.mueller", "BOB_SCHMIDT", "clara.weber", "dave_99"]
domains = ["gmail.com", "bdo.ch", "gmail.com", "outlook.com"]


emails = get_emails(names, domains)
masked_emails = mask_email(emails[0])
names_to_validate = name_validation(names, emails)
filtered_addresses = filter_by_address(emails)
print("\n>",emails,"\n>",masked_emails, "\n>", names_to_validate, "\n>", filtered_addresses)



