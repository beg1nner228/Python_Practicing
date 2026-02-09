# functions task --> Lecture 9 "Functions"
# There is some tasks to power your understanding of functions
#
import sys

print(sys.path, sys.version, sys.platform)

TAX_RATE = 0.20


def calculate_total(*prices, discount=0):
    # total_price = sum(prices)
    total_price = 0

    for price in prices:
        total_price += price

    if discount > 0:
        total_price -= discount
        print(total_price)

    total_price += total_price * TAX_RATE
    return total_price


def print_order(customer_name, *args,**order_details):
    total = calculate_total(*args, discount = 100)
    print(f"Customer Name: {customer_name} and Order Details: {order_details} and Total: {total}")

print_order("Александр", 500, 1500, city="Киев", delivery="Priority")

# Practice with objects lecture 10 --->>>>

class BankAccount:
    """Do not forget to use the CapWords when you give the name to new class"""
    bank_name = "PythonBank"

    def __init__(self, holder_name, balance=0):
        self.balance = balance
        self.holder_name = holder_name

    def __str__(self):
        return f"The Balance Owner - {self.holder_name}. The Balance - {self.balance}"

    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if self.balance < amount:
            print(f"You don`t have enough money to withdraw. Your balance is only ${self.balance}")
        else:
            self.balance -= amount
            print(f"The Operation was successful. You withdrawn ${amount}. Your balance is: {self.balance}")

account1 = BankAccount("John", 1000)
account2 = BankAccount("Rick", 620)
account3 = BankAccount("Jamie", 500)
print(account1.holder_name)
print(account1.balance)
print(account2.holder_name)
print(account2.balance)
print(account3.holder_name)
print(account3.balance)
print(account1.withdraw(1001), account2.withdraw(620), account3.withdraw(500))
print(account1.balance, account2.balance, account3.balance)
print(account1, "|", account2, "|", account3)



# Practice with objects methods lecture 11 --->>>>

class Box:

    def __new__(cls, *args, **kwargs):
        return object.__new__(cls)

    def __init__(self, item, item_count):
        self.item = item
        self.item_count = int(item_count)

    def __add__(self, other):
        self.item_count += other
        return self

    def __str__(self):
        return f"""{self.item} - amount {self.item_count}"""


new_box = Box("Toy", 1)
new_box += 1
print(new_box)

# Practice with loops lecture 13 --->>>>
