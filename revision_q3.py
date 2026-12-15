# Revision (Lessons 1-4)
# Question 3: Savings plan with a bonus (95/95, one hint taken), 15 Dec 2026
#
# Notes used: Lesson 1, 1.3, 1.6, 1.7 | Lesson 2, 2.7 | Lesson 3, 3.2, 3.4 |
#             Lesson 4, 4.3, 4.6, 4.7
#
# A customer saves the same amount every month. The bank adds a £5.00 bonus
# in every third month (3, 6, 9 ...). Ask for the monthly saving and the
# number of months. Each month, show what was saved (and any bonus) and the
# running total. After the last month, show the customer's own savings,
# how many bonuses there were and what they were worth, and the final total.
#
# Run 1 test inputs: 50, 7
#   Monthly saving: £50
#   Number of months: 7
#   Month 1: saved £50.00. Total: £50.00
#   Month 2: saved £50.00. Total: £100.00
#   Month 3: saved £50.00 + £5.00 bonus. Total: £155.00
#   Month 4: saved £50.00. Total: £205.00
#   Month 5: saved £50.00. Total: £255.00
#   Month 6: saved £50.00 + £5.00 bonus. Total: £310.00
#   Month 7: saved £50.00. Total: £360.00
#   Your savings: £350.00
#   Bonuses: 2, worth £10.00
#   Final total: £360.00
#
# Run 2 test inputs: 20, 2
#   Monthly saving: £20
#   Number of months: 2
#   Month 1: saved £20.00. Total: £20.00
#   Month 2: saved £20.00. Total: £40.00
#   Your savings: £40.00
#   Bonuses: 0, worth £0.00
#   Final total: £40.00
# ---------------------------------------------------------------
bonus = 5.00

monthly_saving = float(input("Monthly saving: £"))
# int, not float: months are whole numbers, and range() only accepts an int
# (range(1, 7.0) would crash with a TypeError)
no_of_months = int(input("Number of months: "))

total = 0
bonus_count = 0

for month in range(1, no_of_months + 1):
    # month % 3 is the remainder after dividing by 3; it is 0 only for
    # months 3, 6, 9 ..., which are the bonus months
    if month % 3 == 0:
        total += monthly_saving + bonus
        bonus_count += 1
        print(f"Month {month}: saved £{monthly_saving:.2f} + £{bonus:.2f} bonus. Total: £{total:.2f}")
    else:
        total += monthly_saving
        print(f"Month {month}: saved £{monthly_saving:.2f}. Total: £{total:.2f}")

bonus_total = bonus * bonus_count
own_savings = total - bonus_total

print(f"Your savings: £{own_savings:.2f}")
print(f"Bonuses: {bonus_count}, worth £{bonus_total:.2f}")
print(f"Final total: £{total:.2f}")
