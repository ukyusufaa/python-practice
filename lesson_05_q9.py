# Lesson 5, Question 9: Flag large payments
# Mark: 96/100
# Picks out every payment over a limit into a NEW list, leaving the original untouched.

payments = [12.50, 150.00, 8.99, 75.00, 220.00, 30.00]

# "limit" says what this number is for: the line payments are compared against
limit = float(input("Flag payments over: £"))

# Build a NEW list instead of removing items from "payments".
# The original list is the customer's real record and must stay complete:
# we still need all 6 payments, e.g. to print "2 of 6". If we removed the
# small ones from "payments", that record would be lost (Lesson 5, section 5.7).
large_payments = []

for payment in payments:
    if payment > limit:
        large_payments.append(payment)   # keep only the ones over the limit

# After the loop: check for an empty list first (Lesson 5, section 5.4)
if len(large_payments) == 0:
    print(f"No payments over £{limit:.2f}")
else:
    print(f"Large payments: {large_payments}")
    print(f"{len(large_payments)} of {len(payments)} payments are over £{limit:.2f}")
