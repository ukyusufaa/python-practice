# Lesson 5, Question 11: Bills go up
# Mark: 100/100
# Raises every bill in the list by a percentage, then prints them numbered.

bills = [45.0, 30.0, 12.5, 60.0]

price_rise = float(input("Price rise (%): "))

# Loop 1: CHANGE every bill inside the list (Lesson 5, section 5.8, Way 1).
# range(len(bills)) gives the positions 0, 1, 2, 3, so bills[i] = ... puts the
# new amount back into the list's own locker.
# "for bill in bills:" would NOT work: "bill" only holds a COPY of each number,
# so changing it changes the copy, and the list stays exactly the same.
for i in range(len(bills)):
    increase = bills[i] * price_rise / 100   # e.g. 2% of 45.0 is 0.9
    bills[i] = bills[i] + increase

# Loop 2: PRINT the bills, numbered from 1 (Lesson 5, section 5.8, Way 2).
# enumerate() hands over a counter and the item each round; start=1 counts from 1.
for number, bill in enumerate(bills, start=1):
    print(f"{number}. £{bill:.2f}")
