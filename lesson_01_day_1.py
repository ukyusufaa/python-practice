# Lesson 1, Day 1: sections 1.1 to 1.5 (values, variables and types)
# Result: passed, average 85.2


# ---------------------------------------------------------------
# Question 1 (Lesson 1, section 1.2)
# Create customer_name holding Sara Khan, balance holding 500.75 and
# account_open holding True. Print each one. Then add 49.25 to balance
# using the variable itself on the right side, and print balance again.
# ---------------------------------------------------------------
customer_name = "Sara Khan"
balance = 500.75
account_open = True   # bool: capital T, no quotes

print("Customer name:", customer_name)
print("Balance:", balance)
print("Account open:", account_open)

balance = balance + 49.25   # right side first: 500.75 + 49.25, then store it back
print("New balance:", balance)


# ---------------------------------------------------------------
# Question 2 (Lesson 1, section 1.2: naming rules and style)
# A trainee wrote these bad names: 2nd_payment, MonthlyFee, x (for a deposit).
# Comment on what's wrong with each. Then create correctly named variables
# for: second payment 75.50, monthly fee 5, deposit 120.00. Print all three.
# ---------------------------------------------------------------
# 2nd_payment: can't start with a number, so it's a SyntaxError
# MonthlyFee:  runs, but employers expect lowercase words joined by underscores
# x:           runs, but tells the reader nothing about what it holds

second_payment = 75.50
monthly_fee = 5
deposit = 120.00

print("Second payment:", second_payment)
print("Monthly fee:", monthly_fee)
print("Deposit:", deposit)


# ---------------------------------------------------------------
# Question 3 (Lesson 1, sections 1.3 and 1.5)
# Create years_as_customer = 7, interest_rate = 1.5, frozen = False and
# branch = Nuneaton. Print the type of each. Then print the type of
# years_as_customer + interest_rate, with a comment explaining the result.
# ---------------------------------------------------------------
years_as_customer = 7
interest_rate = 1.5
frozen = False
branch = "Nuneaton"

print("Years as customer:", type(years_as_customer))   # int
print("Interest rate:", type(interest_rate))           # float
print("Frozen:", type(frozen))                         # bool
print("Branch:", type(branch))                         # str

years_plus_rate = years_as_customer + interest_rate
print("Years plus rate:", type(years_plus_rate))   # int + float always gives a float


# ---------------------------------------------------------------
# Question 4 (Lesson 1, section 1.4)
# Store with the correct type: account number 00456789, sort code 20-45-77,
# PIN 0912, balance 1200.50, years as a customer 3, account open: yes.
# Comment on each line saying why. Print each one.
# ---------------------------------------------------------------
account_number = "00456789"   # str: no maths, and the leading zeros must stay
sort_code = "20-45-77"        # str: has dashes, and no maths
pin = "0912"                  # str: leading zero matters; we compare it, never add it
balance = 1200.50             # float: maths with pence
years_as_customer = 3         # int: whole-number maths
account_open = True           # bool: a yes/no fact, so True, not the text "yes"

print("Account number:", account_number)
print("Sort code:", sort_code)
print("PIN:", pin)
print("Balance:", balance)
print("Years as customer:", years_as_customer)
print("Account open:", account_open)


# ---------------------------------------------------------------
# Question 5 (Lesson 1, section 1.5)
# A trainee stored balance = "750.25" by mistake. Print type(balance),
# then type(750.25). Comment on which one tells you what's really in the box.
# ---------------------------------------------------------------
balance = "750.25"

print("Balance:", type(balance))        # str: type(variable) shows what's really in the box
print("Typed value:", type(750.25))     # float: only describes the number typed in the brackets
