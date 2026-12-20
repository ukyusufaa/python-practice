# Lesson 5, Question 6: Valid deposits only
# Mark: 99/100
# Asks for 4 deposits and keeps only the valid ones (more than £0) in a list.

# Empty list made BEFORE the loop, so it isn't emptied every round (Lesson 5, section 5.5)
deposits = []
total_deposits = 4   # how many deposits to ask for

for number in range(1, total_deposits + 1):
    amount = float(input(f"Deposit {number}: £"))
    if amount > 0:
        # append() is ONLY here, so bad amounts (0 or negative) never get into
        # the list. If it were outside the if, every amount would be saved,
        # including the invalid ones, and the list would be wrong.
        deposits.append(amount)
    else:
        print("Deposit must be more than £0. Not added.")

# After the loop: the list holds only valid deposits, so len() counts only those
print(deposits)
print(f"{len(deposits)} valid deposits saved.")
