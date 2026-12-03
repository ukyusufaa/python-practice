# Lesson 3, Day 2: sections 3.6 to 3.10 (and/or/not, nesting, truthiness, edge cases)
# Result: passed, average 95.8


# ---------------------------------------------------------------
# Question 1 (Lesson 3, section 3.6)
# Accept an amount only if it's more than 0 AND 250 or less.
# Test: 100, 250, 300, -5
# ---------------------------------------------------------------
text_withdrawal = input("Withdrawal amount: £")
withdrawal = float(text_withdrawal)

if withdrawal > 0 and withdrawal <= 250:   # with "or", 300 passes (> 0) and -5 passes (<= 250)
    print("Amount accepted.")
else:
    print("Amount must be between £0.01 and £250.")


# ---------------------------------------------------------------
# Question 2 (Lesson 3, section 3.6)
# Paper statements: yes/y switches on, no/n switches off, anything else
# asks again. Test: space, Y, space   NO   yes   maybe
# ---------------------------------------------------------------
paper = input("Paper statements? (yes/no): ").strip().lower()

if paper == "yes" or paper == "y":   # 'or "y"' alone is a bug: "y" is truthy, so the if always passes
    print("Paper statements switched on.")
elif paper == "no" or paper == "n":
    print("Paper statements switched off.")
else:
    print("Please answer yes or no.")


# ---------------------------------------------------------------
# Question 3 (Lesson 3, section 3.7)
# Nested if: only ask for an amount after a correct PIN.
# Test: 0427 + 100   0427 + 300   1234
# ---------------------------------------------------------------
correct_pin = "0427"

pin = input("Enter PIN: ").strip()
if pin == correct_pin:
    amount = float(input("Amount: £").strip())
    if amount > 0 and amount <= 250:
        print(f"Withdrawal of £{amount:.2f} approved.")
    else:
        print("Amount must be between £0.01 and £250.")
else:
    print("Wrong PIN.")   # the amount question is inside the outer if's block, so a wrong PIN skips it


# ---------------------------------------------------------------
# Question 4 (Lesson 3, section 3.8)
# Use not and truthiness (no == and no len()) to reject an empty name.
# Test: Enter only   3 spaces   space, sara malik, space
# ---------------------------------------------------------------
customer_name = input("Customer name: ").strip()   # spaces only -> strip leaves "", which is falsy, so "not" catches it
if not customer_name:
    print("Name can't be empty.")
else:
    print(f"Welcome, {customer_name.title()}.")


# ---------------------------------------------------------------
# Question 5 (Lesson 3, sections 3.9 and 3.10)
# Edge cases. Balance 400.0, daily limit 250.
# Test: 0, 250, 250.01, 400.01
# ---------------------------------------------------------------
balance = 400.0

withdrawal = float(input("Withdrawal amount: £"))

if withdrawal <= 0:
    print("Amount must be more than £0.")
elif withdrawal > balance:
    print("Insufficient funds.")
elif withdrawal > 250:   # ">" means strictly more than: 250 is False (approved), 250.01 is True (refused)
    print("Over daily limit of £250.")
else:
    balance -= withdrawal
    print(f"Withdrawal approved. New balance: £{balance:.2f}")
