# Lesson 5, Question 14: Most expensive and cheapest month
# Mark: 98/100
# Finds the most expensive and cheapest bill, and which month each was, without max()/min().

bills = []
monthly_bills = 5

for number in range(1, monthly_bills + 1):
    utility_bill = float(input(f"Month {number} bill: £"))
    bills.append(utility_bill)

# Start with the FIRST bill, not 0 (Lesson 5, section 5.10).
# The answer must be a real bill from the list. For the cheapest, starting
# at 0 would be wrong: no bill is less than 0, so "cheapest" would stay at
# £0.00, a value that isn't even in the list. The same goes for "biggest"
# if every value were negative. Starting with bills[0] always works.
expensive_bill = bills[0]
expensive_position = 0
for i in range(len(bills)):
    if bills[i] > expensive_bill:   # > not >=, so a tie keeps the FIRST month
        expensive_bill = bills[i]
        expensive_position = i

cheapest_bill = bills[0]
cheapest_position = 0
for i in range(len(bills)):
    if bills[i] < cheapest_bill:    # < for the smallest; a tie keeps the first
        cheapest_bill = bills[i]
        cheapest_position = i

# Month number = position + 1, because positions start at 0
print(f"Most expensive: Month {expensive_position + 1} at £{expensive_bill:.2f}")
print(f"Cheapest: Month {cheapest_position + 1} at £{cheapest_bill:.2f}")
