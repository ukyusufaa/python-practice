# Lesson 5, Question 12: Market stall takings
# Mark: 99/100
# Records each day's takings until q, then reports days, total, average, best and worst day.

takings = []

while True:
    text_amount = input("Day's takings (or q to finish): £").strip().lower()
    if text_amount == "q":   # check q BEFORE float(), or float("q") gives a ValueError
        break
    amount = float(text_amount)
    if amount >= 0:          # 0 is allowed: a day with no sales is still a real day
        takings.append(amount)
    else:
        print("Takings can't be negative.")

# Check the list isn't empty BEFORE using the built-in tools (Lesson 5, section 5.9).
# With an empty list, the average divides by len(takings), which is 0, so it
# crashes with a ZeroDivisionError. max() and min() crash with a ValueError,
# because there are no values to compare.
if len(takings) == 0:
    print("No takings entered.")
else:
    print(f"Days: {len(takings)}")
    print(f"Total: £{sum(takings):.2f}")
    print(f"Average per day: £{sum(takings) / len(takings):.2f}")
    print(f"Best day: £{max(takings):.2f}")
    print(f"Worst day: £{min(takings):.2f}")
