# Lesson 5 - Question 25: Price rise preview
# Yusuf Ahmad Ali
# Marked 92/100 (pass) - corrected version

bills = ["Rent", "Council Tax", "Energy", "Phone"]
costs = [650.0, 140.0, 120.0, 25.0]

price_rise = float(input("Price rise (%): "))
if price_rise <= 0 or price_rise > 50:
    print("Rise must be more than 0 and no more than 50.")
else:
    # new_costs = costs would NOT make a new list: both names would point to
    # the SAME list, so raising new_costs would raise costs too. The "old"
    # prices and the old total would then show the new prices, and the extra
    # per month would be £0.00. .copy() makes a separate list to change.
    new_costs = costs.copy()

    # FIX: no extra "position" variable needed. i is the position of the
    # bill being worked on, and we go through every bill (no search).
    for i in range(len(new_costs)):
        # FIX: one clear step. Old cost plus the rise, back into the same locker
        new_costs[i] = new_costs[i] + new_costs[i] * price_rise / 100

    for i in range(len(bills)):
        # FIX: "->" (minus then greater-than), as in the question
        print(f"{bills[i]}: £{costs[i]:.2f} -> £{new_costs[i]:.2f}")

    print(f"Old total: £{sum(costs):.2f}")
    print(f"New total: £{sum(new_costs):.2f}")
    print(f"Extra per month: £{sum(new_costs) - sum(costs):.2f}")
