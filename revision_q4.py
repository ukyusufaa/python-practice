# Revision Question 4 - Setting up standing orders
# Asks for 3 standing orders (payee and monthly amount).
# Each amount must be between £1.00 and £500.00 inclusive.
# Prints the monthly total and how many orders are over £100.00.

number_of_orders = 3

total = 0
orders_over_100 = 0

for order in range(1, number_of_orders + 1):
    payee = input(f"Standing order {order} payee: ").strip().title()
    amount = float(input(f"Standing order {order} amount: £"))

    # or: the amount is invalid if it is too small OR too big.
    # A number can't be both at once, so and would never be True.
    while amount < 1.00 or amount > 500.00:
        print("Amount must be between £1.00 and £500.00.")
        amount = float(input(f"Standing order {order} amount: £"))

    total += amount
    print(f"Added: {payee}, £{amount:.2f}")

    # > not >=: exactly £100.00 is not "over" £100.00, so it must not count.
    if amount > 100.00:
        orders_over_100 += 1

print(f"Total each month: £{total:.2f}")
print(f"Orders over £100.00: {orders_over_100}")
