# Lesson 5, Question 20: Flag low balances
# Mark: 99/100
# Goes through two lists that line up, flags low balances and counts them.

# Two parallel lists: the SAME position means the SAME customer (Lesson 5, section 5.14)
names = ["Aisha Khan", "Omar Ali", "Bilal Hussain", "Sara Malik"]
balances = [250.0, -40.0, 0.0, 1200.5]

limit = float(input("Flag balances below: £"))

flagged_count = 0   # a counter, so the name says it counts (Lesson 4, section 4.7)

# range(len(names)) gives the positions 0, 1, 2, 3 (Lesson 5, section 5.8)
for i in range(len(names)):
    # The SAME i is used on both lists, so names[i] and balances[i] are always
    # the same customer. If the lists got out of step (e.g. a name added to one
    # list but not the other), names[i] would be printed with SOMEONE ELSE'S
    # balance, and the wrong customer could be flagged.
    if balances[i] < limit:
        print(f"{names[i]}: £{balances[i]:.2f} - FLAGGED")
        flagged_count += 1
    else:
        print(f"{names[i]}: £{balances[i]:.2f}")

print(f"Customers flagged: {flagged_count}")
