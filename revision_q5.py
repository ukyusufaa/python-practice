# Revision Question 5 - Weekly overtime claim
# Asks for overtime hours for 5 days (0 to 4 hours each, decimals allowed).
# Prints total hours, overtime pay, days with overtime, and an approval message.

pay_rate = 15.50
days = 5

total_hours = 0
days_with_overtime = 0

for day in range(1, days + 1):
    hours = float(input(f"Day {day} overtime hours: "))

    # or: hours are invalid if below 0 OR above 4.
    # They can't be both at once, so and would never be True.
    while hours < 0 or hours > 4:
        print("Hours must be between 0 and 4.")
        hours = float(input(f"Day {day} overtime hours: "))

    total_hours += hours

    # > not >=: a day with 0 hours had no overtime, so it must not count.
    if hours > 0:
        days_with_overtime += 1

print(f"Total overtime: {total_hours:.1f} hours")
print(f"Overtime pay: £{total_hours * pay_rate:.2f}")
print(f"Days with overtime: {days_with_overtime}")

# Decide using the WEEK'S TOTAL, not the last day's hours.
if total_hours == 0:
    print("No overtime this week.")
elif total_hours >= 10:
    print("Manager approval needed.")
else:
    print("Approved automatically.")
