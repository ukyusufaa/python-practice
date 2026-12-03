# Lesson 1, Day 2: sections 1.6 to 1.10 (input, converting, operators, errors)
# Result: passed, average 93.4


# ---------------------------------------------------------------
# Question 1 (Lesson 1, section 1.6)
# The balance is 250.50. Ask "Deposit: £", convert and store the deposit,
# add it to the balance and print the new balance. Also print the type of
# the converted deposit. Test input: 100.25
# ---------------------------------------------------------------
balance = 250.50

deposit_text = input("Deposit: £")   # input() always gives text
deposit = float(deposit_text)        # store the converted number
new_balance = balance + deposit

print("New balance:", new_balance)
print("Deposit type:", type(deposit))   # float


# ---------------------------------------------------------------
# Question 2 (Lesson 1, section 1.7)
# Balance 1000, interest multiplier 1.01. Print: the balance after one month,
# how many £20 notes fit in 170, the pounds left over, and 10 / 2 with a
# comment on why it has a decimal point.
# ---------------------------------------------------------------
balance = 1000
interest_multiplier = 1.01

balance_after_one_month = balance * interest_multiplier
twenty_pound_notes = 170 // 20   # whole-number division
pounds_left_over = 170 % 20      # remainder
division_result = 10 / 2         # the answer is whole, but / always gives a float

print("Balance after one month:", balance_after_one_month)
print("Twenty pound notes:", twenty_pound_notes)
print("Pounds left over:", pounds_left_over)
print("Division result:", division_result)


# ---------------------------------------------------------------
# Question 3 (Lesson 1, section 1.8)
# Run the trainee's code with 50 and let it crash. Comment on the error,
# the line that crashed and the line with the real bug. Then fix it.
# ---------------------------------------------------------------
# Trainee's code (commented out so this file runs):
# balance = 500.00
# deposit = input("Deposit: £")
# new_balance = balance + deposit      # crashes here
# print("New balance:", new_balance)
#
# TypeError on line 3: can't add a float and a str.
# The real bug is line 2: the deposit was never converted from text.
#
# The traceback looks like this (read it from the bottom up):
# TypeError: unsupported operand type(s) for +: 'float' and 'str'

balance = 500.00
deposit_text = input("Deposit: £")
deposit = float(deposit_text)        # the fix: convert before doing maths
new_balance = balance + deposit
print("New balance:", new_balance)


# ---------------------------------------------------------------
# Question 4 (Lesson 1, section 1.6, Style B)
# Balance 300.00. Ask "Amount (or q to quit): " and tidy with .strip().lower().
# If q, print Goodbye. Otherwise convert, add and print the new balance.
# Test inputs: space, Q, space   and   25.50
# ---------------------------------------------------------------
balance = 300.00

answer = input("Amount (or q to quit): ").strip().lower()
if answer == "q":                 # check for q BEFORE float(), or float("q") crashes
    print("Goodbye.")
else:
    amount = float(answer)
    new_balance = balance + amount
    print("New balance:", new_balance)


# ---------------------------------------------------------------
# Question 5 (Lesson 1, sections 1.8 and 1.9)
# Predict the result of each line, then run them one at a time.
# ---------------------------------------------------------------
balance = 200.0

# int("12.5")          # ValueError: int can't take a decimal point
# "£" + balance        # TypeError: can't join a str and a float
# print(balence)       # NameError: balence doesn't exist (typo)
print(int(" 50 "))     # no error: spaces at the ends are allowed, gives the int 50
