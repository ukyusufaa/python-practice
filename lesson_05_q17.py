# Lesson 5, Question 17: Recent transactions
# Mark: 93/100
# Uses a slice to show the last few transactions, their count and their total.

# This month's transactions, oldest first
transactions = [12.5, 40.0, 8.99, 100.0, 25.0, 60.0, 15.5]

# "how_many" holds a NUMBER (a count), so the name says so
how_many = int(input("How many recent transactions to show? "))

# The slice [-how_many:] means "start how_many from the end, go to the end",
# so it gives the LAST how_many items as a NEW list (Lesson 5, section 5.12).
# It is worked out ONCE and stored in "recent", so the lines below reuse it.
#
# Test run 3 asks for 10 when there are only 7. A slice never crashes: it just
# gives back as many items as there are (all 7). But asking for a POSITION
# that doesn't exist, like transactions[10], WOULD crash with an IndexError.
recent = transactions[-how_many:]

print(f"Last {how_many} transactions: {recent}")
print(f"Showing {len(recent)} of {len(transactions)}")
print(f"Total of these: £{sum(recent):.2f}")
