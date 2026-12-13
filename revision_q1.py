# Revision (Lessons 1-4)
# Question 1: Opening a new account (95/100), 13 Dec 2026
#
# Notes used: Lesson 1, 1.4, 1.6 | Lesson 2, 2.2, 2.4, 2.5, 2.7 |
#             Lesson 3, 3.5, 3.6 | Lesson 4, 4.5
#
# 1. Ask for the full name; remove end spaces, capital letter for each word.
# 2. Ask for an account number; keep asking until it is exactly
#    8 characters and all digits (end spaces removed first).
# 3. Ask for the opening deposit.
# 4. Account type: Premier for £1,000.00 or more, Plus for £100.00 or more,
#    otherwise Basic.
# Print a welcome, the account as **** + last 4 digits, the opening
# balance and the account type.
#
# Run 1 test inputs: space aisha KHAN space, 1234, 1234567a, 01234567, 150
#   Full name:  aisha KHAN
#   Account number: 1234
#   Account number must be exactly 8 digits.
#   Account number: 1234567a
#   Account number must be exactly 8 digits.
#   Account number: 01234567
#   Opening deposit: £150
#   Welcome, Aisha Khan!
#   Account: ****4567
#   Opening balance: £150.00
#   Account type: Plus
#
# Run 2 test inputs: omar ali, 98765432, 1000
#   Full name: omar ali
#   Account number: 98765432
#   Opening deposit: £1000
#   Welcome, Omar Ali!
#   Account: ****5432
#   Opening balance: £1000.00
#   Account type: Premier
# ---------------------------------------------------------------
customer_name = input("Full name: ").strip().title()

# Kept as text: a leading zero (01234567) must stay, and it is
# checked and shown, never used in maths
account_number = input("Account number: ").strip()

# Ends by itself once the number is exactly 8 characters AND all digits
while len(account_number) != 8 or not account_number.isdigit():
    print("Account number must be exactly 8 digits.")
    account_number = input("Account number: ").strip()

opening_deposit = float(input("Opening deposit: £"))

# Biggest limit first: the first True check wins, so if >= 100 came first,
# £1,000 would wrongly be given "Plus"
if opening_deposit >= 1000.00:
    account_type = "Premier"
elif opening_deposit >= 100.00:
    account_type = "Plus"
else:
    account_type = "Basic"

print(f"Welcome, {customer_name}!")
print(f"Account: ****{account_number[-4:]}")
print(f"Opening balance: £{opening_deposit:.2f}")
print(f"Account type: {account_type}")
