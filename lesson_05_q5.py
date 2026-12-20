# Lesson 5, Question 5: Three deposits
# Mark: 100/100
# Asks for 3 deposits, stores them in a list, then reports on the list.

# The empty list is made BEFORE the loop. If it were inside the loop,
# it would be emptied every round, so only the last deposit would be left.
# (Lesson 5, section 5.5)
deposits = []
total_deposits = 3   # how many deposits to ask for, kept in one place

# range(1, 4) gives 1, 2, 3, so the prompt shows Deposit 1, 2 and 3 (Lesson 4, section 4.6)
for number in range(1, total_deposits + 1):
    amount = float(input(f"Deposit {number}: £"))   # text to a decimal number
    deposits.append(amount)   # add this deposit to the END of the list

# These run once, AFTER the loop, so they see all 3 deposits
print(deposits)
print(f"You made {len(deposits)} deposits.")
print(f"Last deposit: £{deposits[-1]:.2f}")
