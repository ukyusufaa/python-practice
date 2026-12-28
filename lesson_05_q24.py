# Lesson 5 - Question 24: Cash withdrawal
# Yusuf Ahmad Ali
# Marked 89/100 (pass) - corrected version

account_numbers = ["1001", "1002", "1003"]
balances = [250.0, 40.0, 1200.5]

text_account_no = input("Account number: ").strip()

# A for loop ends the same way whether it found a match (break) or simply
# ran out of items, so after the loop you can't tell which happened.
# The found flag records it: it only becomes True if a match was made.
found = False
position = 0
for i in range(len(account_numbers)):
    if text_account_no == account_numbers[i]:
        found = True
        position = i   # FIX: store the position in its own variable
        break

if not found:   # FIX: "not found" reads better than "found == False" (section 3.6)
    print("Account not found.")
else:
    withdrawal_amount = float(input("Withdrawal amount: £"))
    if withdrawal_amount <= 0:
        print("Amount must be more than £0.")
    elif withdrawal_amount > balances[position]:
        print(f"Insufficient funds. Balance: £{balances[position]:.2f}")
    else:
        balances[position] -= withdrawal_amount   # changes the list itself (5.3)
        print(f"Withdrawal approved. New balance: £{balances[position]:.2f}")

print("All balances:")
for i in range(len(balances)):
    print(f"{account_numbers[i]}: £{balances[i]:.2f}")   # FIX: colon after the number
