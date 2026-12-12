# Lesson 4: Loops
# Question 9: Car park pay machine (94/100), 12 Dec 2026
#
# Notes used: Lesson 1, 1.6, 1.7 | Lesson 2, 2.7 | Lesson 3, 3.4, 3.6 |
#             Lesson 4, 4.2, 4.3, 4.7
#
# Parking costs 350 pence (£3.50). Accepted coins, typed in pence:
# 20, 50, 100 or 200. Keep asking for coins until at least £3.50 is paid.
# Any other coin: "Coin not accepted." and it is not added.
# A good coin: add it and show the total paid so far in pounds.
# When enough is paid: "Ticket printed.", coins accepted, and change in pounds.
#
# Run 1 test inputs: 100, 30, 200, 20, 100
#   Insert coin (pence): 100
#   Paid so far: £1.00
#   Insert coin (pence): 30
#   Coin not accepted.
#   Insert coin (pence): 200
#   Paid so far: £3.00
#   Insert coin (pence): 20
#   Paid so far: £3.20
#   Insert coin (pence): 100
#   Paid so far: £4.20
#   Ticket printed.
#   Coins accepted: 4
#   Change: £0.70
#
# Run 2 test inputs: 50, 100, 200
#   Insert coin (pence): 50
#   Paid so far: £0.50
#   Insert coin (pence): 100
#   Paid so far: £1.50
#   Insert coin (pence): 200
#   Paid so far: £3.50
#   Ticket printed.
#   Coins accepted: 3
#   Change: £0.00
# ---------------------------------------------------------------
parking_cost = 350      # in pence
total_paid = 0          # in pence: whole numbers, converted to pounds only when printing
coins_accepted = 0

# Keeps asking while less than 350p has been paid; ends by itself
# once the total reaches or goes over 350p
while total_paid < parking_cost:
    coin = int(input("Insert coin (pence): "))
    # "and": the coin is refused only if it matches NONE of the four
    if coin != 20 and coin != 50 and coin != 100 and coin != 200:
        print("Coin not accepted.")
    else:
        total_paid += coin
        coins_accepted += 1
        print(f"Paid so far: £{total_paid / 100:.2f}")

# Worked out after the loop, once the final total is known.
# Inside the loop it would be negative until enough was paid (e.g. -£2.50).
change = total_paid - parking_cost
print("Ticket printed.")
print(f"Coins accepted: {coins_accepted}")
print(f"Change: £{change / 100:.2f}")
