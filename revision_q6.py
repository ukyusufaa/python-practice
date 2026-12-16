# Revision Question 6 - Loyalty points card
# Asks for a customer's name and 4 purchase amounts (each more than £0.00).
# 1 point per whole pound of each purchase. Prints totals and a tier.

number_of_purchases = 4

customer_name = input("Customer name: ").strip().title()

total_spent = 0
total_points = 0
big_purchases = 0

for purchase in range(1, number_of_purchases + 1):
    amount = float(input(f"Purchase {purchase} amount: £"))

    while amount <= 0:
        print("Amount must be more than £0.00.")
        amount = float(input(f"Purchase {purchase} amount: £"))

    total_spent += amount

    # int() on EACH purchase: the pence from each purchase are dropped,
    # because a customer can't earn a point for part of a pound.
    # int(total_spent) at the end would add the pence together first
    # (e.g. £547.14 -> 547 points instead of 545), giving extra points.
    total_points += int(amount)

    # >= not >: exactly £50.00 counts as "£50.00 or more".
    if amount >= 50.00:
        big_purchases += 1

print(f"Customer: {customer_name}")
print(f"Total spent: £{total_spent:.2f}")
print(f"Points earned: {total_points}")
print(f"Purchases of £50.00 or more: {big_purchases}")

# Choose the tier first, then print it once.
if total_points >= 500:
    tier = "Gold"
elif total_points >= 200:
    tier = "Silver"
else:
    tier = "Bronze"

print(f"Tier: {tier}")
