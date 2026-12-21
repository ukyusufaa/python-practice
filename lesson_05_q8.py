# Lesson 5, Question 8: Shopping receipt
# Mark: 100/100
# Prints each price, adds up a total with a loop, then checks it against a budget.

prices = [2.50, 1.20, 4.75, 3.00]

budget = float(input("Budget: £"))

# The total starts at 0 BEFORE the loop. If "total = 0" were inside the loop,
# it would reset to 0 every round, so the total would only ever be the last
# price (£3.00) instead of all 4 added up (Lesson 4, section 4.7).
total = 0

# The loop takes each price out of the list in turn (Lesson 5, section 5.7)
for price in prices:
    print(f"£{price:.2f}")
    total += price   # add this price to the running total

# After the loop: printed once, with the full total
print(f"Items: {len(prices)}")
print(f"Total: £{total:.2f}")

if total > budget:
    print(f"Over budget by £{total - budget:.2f}")
else:
    print(f"Within budget. £{budget - total:.2f} left.")
