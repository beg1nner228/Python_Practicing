# functions task --> lection 9 "Functions"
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