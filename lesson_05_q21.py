# Lesson 5 - Question 21: Recent payments
# Yusuf Ahmad Ali
# Marked 89/100 (pass) - corrected version

payments = []

while True:
    text_amount = input("Payment amount (or done to finish): £").strip().lower()
    if text_amount == "done":
        break
    amount = float(text_amount)
    # FIX: if / else instead of a second while loop. With the inner while,
    # typing "done" after a bad amount crashed with a ValueError, because
    # that inner input went straight into float() without the "done" check.
    if amount <= 0:
        print("Payment must be more than £0.")
    else:
        payments.append(amount)

if len(payments) == 0:
    print("No payments recorded.")
else:
    print(f"Payments recorded: {len(payments)}")
    # A slice never gives an IndexError. If there are fewer than 3 payments,
    # [-3:] just gives back the ones there are. payments[-3] on its own
    # would crash with an IndexError when there are only 1 or 2 payments.
    recent = payments[-3:]   # FIX: one new list, used 3 times below
    print("Recent payments:")
    for number, payment in enumerate(recent, start=1):
        print(f"{number}. £{payment:.2f}")
    # FIX: no extra space at the end of the printed line
    print(f"Recent average: £{sum(recent) / len(recent):.2f}")
