# Lesson 4: Loops
# Question 10: Shopping basket (90/100), 13 Dec 2026
#
# Notes used: Lesson 1, 1.6 | Lesson 2, 2.4, 2.7 | Lesson 3, 3.2, 3.4 |
#             Lesson 4, 4.4, 4.7
#
# Keep asking for item prices until q. Add each price to the subtotal
# and count the items. After q, if the subtotal is £50.00 or more,
# take £5.00 off; otherwise no discount.
# Print the number of items, subtotal, discount and amount to pay.
#
# Run 1 test inputs: 12.50, 20, 17.50, Q
#   Item price (or q to finish): £12.50
#   Item price (or q to finish): £20
#   Item price (or q to finish): £17.50
#   Item price (or q to finish): £Q
#   Items: 3
#   Subtotal: £50.00
#   Discount: £5.00
#   To pay: £45.00
#
# Run 2 test inputs: 9.99, 30, q
#   Item price (or q to finish): £9.99
#   Item price (or q to finish): £30
#   Item price (or q to finish): £q
#   Items: 2
#   Subtotal: £39.99
#   Discount: £0.00
#   To pay: £39.99
# ---------------------------------------------------------------
discount_threshold = 50.00   # spend this much or more to get the discount
discount_amount = 5.00
subtotal = 0
item_count = 0

while True:
    text_item_price = input("Item price (or q to finish): £").strip().lower()
    # q is checked before float(): float("q") would crash with a ValueError
    if text_item_price == "q":
        break
    item_price = float(text_item_price)
    subtotal += item_price
    item_count += 1

# Worked out after the loop, once the subtotal is complete.
# Inside the loop it would be decided on a half-finished subtotal, every time round.
if subtotal >= discount_threshold:     # >= so exactly £50.00 gets the discount
    discount = discount_amount
else:
    discount = 0

amount_to_pay = subtotal - discount

print(f"Items: {item_count}")
print(f"Subtotal: £{subtotal:.2f}")
print(f"Discount: £{discount:.2f}")
print(f"To pay: £{amount_to_pay:.2f}")
