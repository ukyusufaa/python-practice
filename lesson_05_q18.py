# Lesson 5, Question 18: Statement codes
# Mark: 100/100
# Reads codes like "D50.00" (deposit) and "W20.50" (withdrawal) and updates a balance.

codes = ["D50.00", "W20.50", "D15.25", "W8.75", "W30.00"]

balance = float(input("Starting balance: £"))

for code in codes:
    # float("D50.00") gives a ValueError: the letter D is not part of a number,
    # so the conversion fails. Slice the code into its two parts instead
    # (Lesson 5, section 5.12):
    letter = code[0]              # first character: "D" or "W"
    amount = float(code[1:])      # everything after it, e.g. "50.00" -> 50.0

    if letter == "D":
        balance += amount
        print(f"Deposit: £{amount:.2f}")
    else:
        balance -= amount
        print(f"Withdrawal: £{amount:.2f}")

print(f"Final balance: £{balance:.2f}")
