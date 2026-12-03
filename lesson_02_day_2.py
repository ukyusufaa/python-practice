# Lesson 2, Day 2: sections 2.6 to 2.10 (joining text, f-strings, quotes, mistakes)
# Result: passed, average 87.0


# ---------------------------------------------------------------
# Question 1 (Lesson 2, section 2.6)
# balance = 250.5. Print it three ways: with +, with commas, and with an
# f-string to 2 decimal places. Comment on each way.
# ---------------------------------------------------------------
balance = 250.5

print("Balance: £" + str(balance))   # +: must convert with str() yourself, adds no spaces; £250.5 is NOT ok for money
print("Balance: £", balance)         # commas: convert for you but add a space; "£ 250.5" is NOT ok for money
print(f"Balance: £{balance:.2f}")    # f-string: converts for you, spaces only where typed; £250.50 IS ok


# ---------------------------------------------------------------
# Question 2 (Lesson 2, section 2.7, and Lesson 1, section 1.7)
# name = "omar farooq", balance = 1250000.5, months = 6. With one f-string
# each, print the tidied name and balance, then the balance after 6 months
# growing 1% a month (1.01 to the power of months).
# ---------------------------------------------------------------
name = "omar farooq"
balance = 1250000.5
months = 6

print(f"Customer: {name.strip().title()} | Balance: £{balance:,.2f}")
print(f"After {months} months: £{balance * 1.01 ** months:,.2f}")   # ** means power


# ---------------------------------------------------------------
# Question 3 (Lesson 2, section 2.8)
# Print: Holder: Aisha Khan (from a dictionary), It's open, She said "hello"
# ---------------------------------------------------------------
account = {"holder": "Aisha Khan"}

print(f"Holder: {account['holder']}")   # double outside, single inside, so the string doesn't end early
print("It's open")                      # double outside, so the apostrophe doesn't clash
print('She said "hello"')               # single outside, so "hello" keeps its double quotes


# ---------------------------------------------------------------
# Question 4 (Lesson 2, section 2.9)
# Find and fix 5 mistakes in the trainee's code.
# Test: space, q, space   and   yes
# ---------------------------------------------------------------
name = " yusuf ali "
balance = 50
name = name.strip().title()   # was not stored, so the change was thrown away
print(f"Customer: {name}.")

answer = input("Continue? (q to quit): ").strip().upper()
if answer == "Q":   # .upper() makes it "Q", so comparing with "q" could never match
    print("Goodbye.")
else:
    print(f"Balance: £{balance:.2f}")   # "+" with an int gave a TypeError; f-string converts and shows 2 decimal places
    print(f"Balance: £{balance:.2f}")   # the f was missing, and :2f had no dot


# ---------------------------------------------------------------
# Question 5 (Lesson 2, section 2.10)
# Balance 1200. Ask "Deposit in whole pounds: ". If all digits, add it and
# print the new balance with commas and 2 decimal places; otherwise an error.
# Test: space, 250, space   and   25.50
# ---------------------------------------------------------------
balance = 1200

text_deposit = input("Deposit in whole pounds: ").strip()
if text_deposit.isdigit():   # check first: int("25.50") or int("abc") would crash with a ValueError
    deposit = int(text_deposit)
    balance += deposit
    print(f"Deposit accepted. New balance: £{balance:,.2f}")
else:
    print("Deposit must be whole pounds, digits only.")
