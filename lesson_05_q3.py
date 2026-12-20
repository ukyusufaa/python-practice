# Lesson 5, Question 3: Updating the bills
# Mark: 99/100
# Replaces one bill and adds to another, changing the items inside the list.

# Monthly bills in this order: electricity, water, phone (Lesson 5, section 5.1)
bills = [45.0, 30.0, 12.5]

print(bills)

# input() gives text, so convert it to a decimal number (Lesson 1, section 1.6)
new_phone_bill = float(input("New phone bill: £"))

# REPLACING: the old phone bill (12.5) is thrown away and the new amount
# goes into position 2 instead (Lesson 5, section 5.3)
bills[2] = new_phone_bill

# ADDING: the old electricity bill (45.0) is kept and used.
# 45.0 + 5 = 50.0, which goes back into position 0 (Lesson 4, section 4.3)
bills[0] += 5

print(bills)

# The amounts come out of the list, so they are always up to date
print(f"Electricity bill: £{bills[0]:.2f}")
print(f"Phone bill: £{bills[2]:.2f}")
