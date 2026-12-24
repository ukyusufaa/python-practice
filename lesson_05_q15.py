# Lesson 5, Question 15: Spot a large withdrawal
# Mark: 99/100
# Finds the FIRST withdrawal over the limit using a found flag and break.

withdrawals = [30.0, 45.5, 120.0, 60.0, 150.0]

daily_limit = float(input("Daily limit per withdrawal: £"))

found = False         # the flag starts "unticked", BEFORE the loop (Lesson 5, section 5.10)
over_number = 0       # will remember WHICH withdrawal was over the limit
over_amount = 0.0     # will remember HOW MUCH it was

for number, withdrawal in enumerate(withdrawals, start=1):
    if withdrawal > daily_limit:
        found = True
        over_number = number
        over_amount = withdrawal
        # Stop as soon as the FIRST one is found. Without break, the loop would
        # carry on: in test run 1 it would go past 120.0 (withdrawal 3), reach
        # 150.0 (withdrawal 5) and overwrite the details, so the warning would
        # wrongly show withdrawal 5 of £150.00 instead of the first one.
        break

# AFTER the loop: the flag tells us which way it ended
if found:
    print(f"Warning: withdrawal {over_number} of £{over_amount:.2f} is over the £{daily_limit:.2f} limit.")
else:
    print(f"All withdrawals are within the £{daily_limit:.2f} limit.")
