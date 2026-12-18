# Revision Question 8 - Savings goal
# Asks for a goal and a target, then keeps taking deposits (£1-£100 each)
# until the target is reached. Says how many deposits it took and
# whether the total went over the target.

goal_name = input("Goal name: ").strip().title()

target_amount = float(input("Target amount: £"))
while target_amount <= 0:
    print("Target must be more than £0.00.")
    target_amount = float(input("Target amount: £"))

total_saved = 0
deposit_count = 0

# while, not for: we don't know in advance how many deposits it will take.
# < not <=: once the total EQUALS the target, the goal is reached and the
# loop must stop. With <=, it would ask for one deposit too many.
while total_saved < target_amount:
    deposit_count += 1
    deposit = float(input(f"Deposit {deposit_count} amount: £"))

    while deposit < 1.00 or deposit > 100.00:
        print("Deposit must be between £1.00 and £100.00.")
        deposit = float(input(f"Deposit {deposit_count} amount: £"))

    total_saved += deposit
    print(f"Saved so far: £{total_saved:.2f}")

print(f"{goal_name} target reached after {deposit_count} deposits.")

if total_saved > target_amount:
    amount_over = total_saved - target_amount
    print(f"Over target by £{amount_over:.2f}.")
else:
    print("Exactly on target.")
