# Lesson 4: Loops
# Restarted 6 Dec 2026 under the new rules: 12 questions, each needs 85+,
# done in pairs.


# ===============================================================
# PAIR 1 (7 Dec 2026): Q1 96/100, Q2 92/100
# ===============================================================

# ---------------------------------------------------------------
# Question 1: Phone credit top-up (96/100)
#
# Notes used: Lesson 1, 1.6 | Lesson 2, 2.4, 2.7 | Lesson 3, 3.5, 3.6 |
#             Lesson 4, 4.3, 4.4, 4.7
#
# A pay-as-you-go phone starts with £5.00 of credit.
# Keep asking for a top-up amount until the customer types q.
# For each amount:
#   - less than £5 or more than £30: say top-ups must be between
#     £5.00 and £30.00
#   - would take the credit over £50.00: say so
#   - otherwise: add it to the credit and show the top-up and new credit
# When they type q, print how many top-ups were made, the total
# topped up, and the final credit. Money to 2 decimal places.
#
# Test inputs: 10, 2.50, 40, 30, 15, space Q space
#
# Expected output:
#   Top-up amount (or q to quit): 10
#   Topped up £10.00. Credit: £15.00
#   Top-up amount (or q to quit): 2.50
#   Top-ups must be between £5.00 and £30.00.
#   Top-up amount (or q to quit): 40
#   Top-ups must be between £5.00 and £30.00.
#   Top-up amount (or q to quit): 30
#   Topped up £30.00. Credit: £45.00
#   Top-up amount (or q to quit): 15
#   That would take your credit over £50.00.
#   Top-up amount (or q to quit):  Q
#   Top-ups made: 2
#   Total topped up: £40.00
#   Final credit: £45.00
# ---------------------------------------------------------------
phone_credit = 5.00
total_topped_up = 0
count = 0

while True:
    top_up_amount_text = input("Top-up amount (or q to quit): ").strip().lower()
    # Check for q before float(): float("q") would crash with a ValueError
    if top_up_amount_text == "q":
        break
    top_up_amount = float(top_up_amount_text)
    # "or": failing EITHER limit makes the amount bad
    if top_up_amount < 5.00 or top_up_amount > 30.00:
        print("Top-ups must be between £5.00 and £30.00.")
    elif phone_credit + top_up_amount > 50.00:
        print("That would take your credit over £50.00.")
    else:
        phone_credit += top_up_amount
        total_topped_up += top_up_amount
        count += 1
        print(f"Topped up £{top_up_amount:.2f}. Credit: £{phone_credit:.2f}")

# These prints come after the loop so they show once, not every time round
print(f"Top-ups made: {count}")
print(f"Total topped up: £{total_topped_up:.2f}")
print(f"Final credit: £{phone_credit:.2f}")


# ---------------------------------------------------------------
# Question 2: Four-week savings challenge (92/100)
#
# Notes used: Lesson 1, 1.6, 1.7 | Lesson 2, 2.7 | Lesson 3, 3.2, 3.3 |
#             Lesson 4, 4.6, 4.7
#
# A customer saves into a pot every week for 4 weeks.
# Ask for the amount saved each week, showing the week number.
# After all 4 weeks, print:
#   - the total saved
#   - how many weeks they saved £25.00 or more
#   - the average saved per week (total divided by number of weeks)
# Money to 2 decimal places.
#
# Test inputs: 30, 12.50, 25, 18.75
#
# Expected output:
#   Week 1 saving: £30
#   Week 2 saving: £12.50
#   Week 3 saving: £25
#   Week 4 saving: £18.75
#   Total saved: £86.25
#   Weeks of £25.00 or more: 2
#   Average per week: £21.56
# ---------------------------------------------------------------
no_of_weeks = 4

# The total and the counter start before the loop: inside it they
# would reset to 0 every time round
savings_pot = 0
count = 0

# The for loop gives the week number itself, so no separate week counter is needed
for week in range(1, no_of_weeks + 1):
    money = float(input(f"Week {week} saving: £"))
    savings_pot += money
    if money >= 25.00:
        count += 1

print(f"Total saved: £{savings_pot:.2f}")
print(f"Weeks of £25.00 or more: {count}")

# The average is worked out after the loop, once the total is complete.
# Inside the loop it would use an unfinished total and print a wrong average each week.
average = savings_pot / no_of_weeks
print(f"Average per week: £{average:.2f}")
