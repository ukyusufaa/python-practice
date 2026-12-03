# Lesson 3, Day 1: sections 3.1 to 3.5 (comparisons, if, if/else, if/elif/else)
# Result: passed, average 96.6


# ---------------------------------------------------------------
# Question 1 (Lesson 3, section 3.2)
# balance = 75.50. Print 6 comparisons with predictions, then explain = vs ==.
# ---------------------------------------------------------------
balance = 75.50

print(f"balance == 75.5: {balance == 75.5}")       # True
print(f"balance != 75.5: {balance != 75.5}")       # False
print(f"balance > 100: {balance > 100}")           # False
print(f"balance < 0: {balance < 0}")               # False
print(f"balance >= 75.50: {balance >= 75.50}")     # True
print(f"balance <= 75.49: {balance <= 75.49}")     # False

# = stores a value in a variable; == asks whether the variable holds that value


# ---------------------------------------------------------------
# Question 2 (Lesson 3, section 3.3)
# Balance 120.0. Ask "Amount: £". If it's <= balance, take it off and print
# the new balance. Only an if, no else. Always print the thank-you line.
# Test: 45.50   and   200
# ---------------------------------------------------------------
balance = 120.0

amount = float(input("Amount: £").strip())
if amount <= balance:
    balance -= amount
    print(f"Approved. New balance: £{balance:.2f}")
print("Thank you for banking with us.")   # not indented, so it runs after the if every time


# ---------------------------------------------------------------
# Question 3 (Lesson 3, section 3.4)
# Check a PIN with if/else. Test: space, 0427, space   and   427
# ---------------------------------------------------------------
correct_pin = "0427"   # text, not int: keeps the leading zero, and we compare it, never do maths

pin = input("Enter PIN: ").strip()
if pin == correct_pin:
    print("PIN accepted.")
else:
    print("Wrong PIN.")


# ---------------------------------------------------------------
# Question 4 (Lesson 3, section 3.5)
# Balance 300.0. Check a withdrawal in order: 0 or less, more than the
# balance, more than 250, otherwise approve and update the balance.
# Test: -10, 400, 275, 120
# ---------------------------------------------------------------
balance = 300.0

withdrawal = float(input("Withdrawal amount: £").strip())

if withdrawal <= 0:   # without this, a negative amount would ADD money to the balance
    print("Amount must be more than £0.")
elif withdrawal > balance:
    print("Insufficient funds.")
elif withdrawal > 250:
    print("Over daily limit of £250.")
else:
    balance -= withdrawal   # update the variable, then print it
    print(f"Withdrawal approved. New balance: £{balance:.2f}")


# ---------------------------------------------------------------
# Question 5 (Lesson 3, section 3.5)
# Ask "Account balance: £", print it, then print one status line.
# Test: -20, 0, 1500.5
# ---------------------------------------------------------------
balance = float(input("Account balance: £"))
print(f"Balance: £{balance:,.2f}")

# one if/elif/else chain: the first True check runs, the rest are skipped
if balance < 0:
    print("Status: Overdrawn")
elif balance == 0:
    print("Status: Empty")
else:
    print("Status: In credit")
