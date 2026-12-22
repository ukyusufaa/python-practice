# Lesson 5, Question 13: Look up and sort transactions
# Mark: 95/100
# Counts and finds an amount, then shows the list sorted two different ways.

amounts = [25.0, 10.0, 42.5, 10.0, 99.99, 25.0, 10.0]

look_up_amount = float(input("Amount to look up: £"))

# Check with "in" BEFORE using .index(). If the amount isn't in the list,
# .index() crashes with a ValueError (the VALUE isn't there to find).
# It is NOT an IndexError: that one is for asking for a POSITION that
# doesn't exist, like amounts[7] (Lesson 5, sections 5.2 and 5.9).
if look_up_amount in amounts:
    print(f"Times it appears: {amounts.count(look_up_amount)}")
    print(f"First position: {amounts.index(look_up_amount)}")
else:
    print(f"£{look_up_amount:.2f} not found.")

# sorted() gives back a NEW sorted list; "amounts" is not changed
in_order = sorted(amounts)
print(f"Smallest first: {in_order}")
print(f"Original order: {amounts}")

# .sort() changes "amounts" ITSELF (and gives back None, so don't store it)
amounts.sort(reverse=True)
print(f"Biggest first: {amounts}")
