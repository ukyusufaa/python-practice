# Lesson 4: Loops
# Question 8: Group ticket price list (97/100), 10 Dec 2026
#
# Notes used: Lesson 1, 1.6, 1.7 | Lesson 2, 2.7 | Lesson 3, 3.2, 3.4 |
#             Lesson 4, 4.6, 4.7
#
# Group tickets come in even-sized groups only: 2, 4, 6 ...
# Ask for the price of one ticket and the largest group size to show.
# For every even group size from 2 up to the largest size (including it,
# if it is even), print the group size and total price.
# Groups of 6 or more get 10% off, and the line says "(10% off)".
# After the list, print how many group sizes got a discount.
#
# Run 1 test inputs: 12.50, 10
#   Ticket price: £12.50
#   Largest group size: 10
#   Group of 2: £25.00
#   Group of 4: £50.00
#   Group of 6: £67.50 (10% off)
#   Group of 8: £90.00 (10% off)
#   Group of 10: £112.50 (10% off)
#   Groups with a discount: 3
#
# Run 2 test inputs: 8, 5
#   Ticket price: £8
#   Largest group size: 5
#   Group of 2: £16.00
#   Group of 4: £32.00
#   Groups with a discount: 0
# ---------------------------------------------------------------
ticket_price = float(input("Ticket price: £"))
largest_group = int(input("Largest group size: "))

# 10% off each ticket is the same as 10% off the group total
discounted_ticket_price = ticket_price - ticket_price * 10 / 100
discounted_groups = 0

# range(start, stop, step): start at 2, stop BEFORE largest_group + 1
# (so the largest size itself is included when it is even), step up by 2
for group_size in range(2, largest_group + 1, 2):
    # >= so a group of exactly 6 gets the discount; > would wrongly leave 6 out
    if group_size >= 6:
        print(f"Group of {group_size}: £{discounted_ticket_price * group_size:.2f} (10% off)")
        discounted_groups += 1
    else:
        print(f"Group of {group_size}: £{ticket_price * group_size:.2f}")

print(f"Groups with a discount: {discounted_groups}")
