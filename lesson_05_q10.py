# Lesson 5, Question 10: Expense tracker
# Mark: 95/100
# Builds a list of expenses until the user types q, then prints a numbered list and total.

# Empty list BEFORE the loop, so it isn't emptied every round (Lesson 5, section 5.5)
expenses = []

while True:
    # Clean the answer so " Q " and "q" both count as q (Lesson 2, section 2.4)
    text_amount = input("Expense (or q to finish): £").strip().lower()

    # Check for q BEFORE float(). float("q") cannot turn "q" into a number,
    # so it would crash the program with a ValueError (a bad conversion,
    # Lesson 1, section 1.6). Checking first means "q" never reaches float().
    if text_amount == "q":
        break   # jump straight out of the loop (Lesson 4, section 4.4)

    amount = float(text_amount)   # only reached if it wasn't q
    if amount > 0:
        expenses.append(amount)   # only valid expenses go into the list
    else:
        print("Expense must be more than £0.")

# After the loop: check for an empty list first (Lesson 5, section 5.4)
if len(expenses) == 0:
    print("No expenses entered.")
else:
    total = 0    # running total starts BEFORE the loop
    number = 1   # line number for the numbered list
    for expense in expenses:
        print(f"{number}. £{expense:.2f}")
        total += expense
        number += 1
    print(f"Number of expenses: {len(expenses)}")
    print(f"Total: £{total:.2f}")
