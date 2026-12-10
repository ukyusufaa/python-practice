# Lesson 4: Loops
# Question 7: Car losing value (93/100), 10 Dec 2026
#
# Notes used: Lesson 1, 1.6, 1.7 | Lesson 2, 2.7 | Lesson 3, 3.2 |
#             Lesson 4, 4.2, 4.3, 4.7
#
# A car loses 20% of its value every year. Ask for its current value.
# Keep working out the value year by year until it is worth LESS than
# £5,000.00, printing the year number and new value each year.
# Then print how many years it took and the total value lost.
# If it is already worth less than £5,000.00: no years, 0 years, £0.00 lost.
#
# Run 1 test input: 12000
#   Car value: £12000
#   Year 1: £9600.00
#   Year 2: £7680.00
#   Year 3: £6144.00
#   Year 4: £4915.20
#   Below £5000.00 after 4 years.
#   Total value lost: £7084.80
#
# Run 2 test input: 4000
#   Car value: £4000
#   Below £5000.00 after 0 years.
#   Total value lost: £0.00
# ---------------------------------------------------------------
# The starting value is kept unchanged, so the total lost can be worked out at the end
starting_value = float(input("Car value: £"))
car_value = starting_value
year = 0

# Keeps going while the car is worth £5,000.00 or more; ends by itself
# once the value drops below £5,000.00 (>= so exactly £5,000.00 gets another year)
while car_value >= 5000.00:
    year += 1
    value_drop = car_value * 20 / 100
    car_value -= value_drop
    print(f"Year {year}: £{car_value:.2f}")

value_lost = starting_value - car_value
print(f"Below £5000.00 after {year} years.")
print(f"Total value lost: £{value_lost:.2f}")
