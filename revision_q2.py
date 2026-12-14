# Revision (Lessons 1-4)
# Question 2: Weekly budget tracker (92/100), 14 Dec 2026
#
# Notes used: Lesson 1, 1.6, 1.7 | Lesson 2, 2.4, 2.7 |
#             Lesson 3, 3.2, 3.4, 3.5, 3.7 | Lesson 4, 4.3, 4.4, 4.7
#
# Weekly budget £100.00. Keep asking for purchase amounts until q.
# £0 or less: message, not counted. Otherwise add it and count it, then
# show the total spent and either how much is left (£100.00 or less)
# or how much they're over budget.
# After q: number of purchases, total spent, and a status:
# Under budget / Exactly on budget / Over budget.
#
# Run 1 test inputs: 25.50, 0, 30, 44.50, q
#   Purchase amount (or q to finish): £25.50
#   Spent so far: £25.50. Left: £74.50
#   Purchase amount (or q to finish): £0
#   Amount must be more than £0.
#   Purchase amount (or q to finish): £30
#   Spent so far: £55.50. Left: £44.50
#   Purchase amount (or q to finish): £44.50
#   Spent so far: £100.00. Left: £0.00
#   Purchase amount (or q to finish): £q
#   Purchases: 3
#   Total spent: £100.00
#   Status: Exactly on budget
#
# Run 2 test inputs: 60, 55.25, Q
#   Purchase amount (or q to finish): £60
#   Spent so far: £60.00. Left: £40.00
#   Purchase amount (or q to finish): £55.25
#   Spent so far: £115.25. Over budget by £15.25!
#   Purchase amount (or q to finish): £Q
#   Purchases: 2
#   Total spent: £115.25
#   Status: Over budget
#
# Run 3 test inputs: 10, q
#   Purchase amount (or q to finish): £10
#   Spent so far: £10.00. Left: £90.00
#   Purchase amount (or q to finish): £q
#   Purchases: 1
#   Total spent: £10.00
#   Status: Under budget
# ---------------------------------------------------------------
weekly_budget = 100.00
total_spent = 0
purchase_count = 0

while True:
    text_amount = input("Purchase amount (or q to finish): £").strip().lower()
    if text_amount == "q":
        break
    amount = float(text_amount)

    # Checked BEFORE adding, so a bad amount (0 or negative) never
    # changes the total or the count
    if amount <= 0:
        print("Amount must be more than £0.")
    else:
        total_spent += amount
        purchase_count += 1
        if total_spent <= weekly_budget:     # the budget variable, not a typed 100
            left = weekly_budget - total_spent
            print(f"Spent so far: £{total_spent:.2f}. Left: £{left:.2f}")
        else:
            # Total minus budget gives a positive amount over;
            # budget minus total would give a negative number (-15.25)
            over = total_spent - weekly_budget
            print(f"Spent so far: £{total_spent:.2f}. Over budget by £{over:.2f}!")

print(f"Purchases: {purchase_count}")
print(f"Total spent: £{total_spent:.2f}")

if total_spent < weekly_budget:
    status = "Under budget"
elif total_spent == weekly_budget:
    status = "Exactly on budget"
else:
    status = "Over budget"
print(f"Status: {status}")             # printed once, after the decision
