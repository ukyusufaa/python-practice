# Lesson 4: Loops
# PAIR 2 (8 Dec 2026): Q3 99/100, Q4 97/100


# ---------------------------------------------------------------
# Question 3: Setting a new PIN (99/100)
#
# Notes used: Lesson 1, 1.4 | Lesson 2, 2.2, 2.4, 2.5 | Lesson 3, 3.6 |
#             Lesson 4, 4.5, 4.7
#
# A bank customer is choosing a new PIN.
# Keep asking for a 4-digit PIN until what they type (after removing
# spaces from the ends) is exactly 4 characters long and all digits.
# Each wrong PIN: say it must be exactly 4 digits.
# Once valid, print the PIN masked as ** plus its last 2 digits, and
# how many attempts it took (counting the valid one).
# No while True and no break: the loop must end by itself.
#
# Test inputs: 123, 12a4, 04275, space 0427 space
#
# Expected output:
#   Choose a 4-digit PIN: 123
#   PIN must be exactly 4 digits.
#   Choose a 4-digit PIN: 12a4
#   PIN must be exactly 4 digits.
#   Choose a 4-digit PIN: 04275
#   PIN must be exactly 4 digits.
#   Choose a 4-digit PIN:  0427
#   PIN set: **27
#   Attempts: 4
# ---------------------------------------------------------------
# Stored as text so the leading zero stays; a PIN is compared, never added
new_pin = input("Choose a 4-digit PIN: ").strip()
attempts = 1

# No break needed: the loop ends by itself once a 4-digit PIN is typed,
# because the condition becomes False
while len(new_pin) != 4 or not new_pin.isdigit():
    print("PIN must be exactly 4 digits.")
    attempts += 1
    new_pin = input("Choose a 4-digit PIN: ").strip()

print(f"PIN set: **{new_pin[-2:]}")
print(f"Attempts: {attempts}")


# ---------------------------------------------------------------
# Question 4: Paying three bills (97/100)
#
# Notes used: Lesson 1, 1.6 | Lesson 2, 2.7 | Lesson 3, 3.6 |
#             Lesson 4, 4.3, 4.6, 4.7, 4.8
#
# A customer has £500.00 and needs to pay 3 bills.
# For each bill, ask for the amount (showing the bill number).
# Valid only if more than £0 and no more than the current balance.
# If not valid, show the current balance and ask for the SAME bill again.
# Once valid, take it off the balance and show the bill number and
# new balance. After all 3 bills, print the total paid and final balance.
#
# Test inputs: 120, -5, 0, 75.50, 400, 280
#
# Expected output:
#   Bill 1 amount: £120
#   Bill 1 paid. Balance: £380.00
#   Bill 2 amount: £-5
#   Amount must be more than £0 and no more than your balance of £380.00.
#   Bill 2 amount: £0
#   Amount must be more than £0 and no more than your balance of £380.00.
#   Bill 2 amount: £75.50
#   Bill 2 paid. Balance: £304.50
#   Bill 3 amount: £400
#   Amount must be more than £0 and no more than your balance of £304.50.
#   Bill 3 amount: £280
#   Bill 3 paid. Balance: £24.50
#   Total paid: £475.50
#   Final balance: £24.50
# ---------------------------------------------------------------
account_balance = 500.00
no_of_bills = 3
total_paid = 0

for bill_number in range(1, no_of_bills + 1):
    bill_amount = float(input(f"Bill {bill_number} amount: £"))
    # Inside the for loop so a bad amount asks for the SAME bill again,
    # instead of moving on to the next bill
    while bill_amount <= 0 or bill_amount > account_balance:
        print(f"Amount must be more than £0 and no more than your balance of £{account_balance:.2f}.")
        bill_amount = float(input(f"Bill {bill_number} amount: £"))

    # Updated after the inner loop, so only a valid amount is taken off.
    # Before it, an invalid amount like -5 would be taken off too.
    account_balance -= bill_amount
    total_paid += bill_amount
    print(f"Bill {bill_number} paid. Balance: £{account_balance:.2f}")

print(f"Total paid: £{total_paid:.2f}")
print(f"Final balance: £{account_balance:.2f}")
