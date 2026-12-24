# Lesson 5, Question 16: What-if budget
# Mark: 93/100
# Tries out a food cut on a COPY of the budget, so the real plan stays the same.

# Monthly costs in this order: rent, food, bills, phone
monthly_costs = [450.0, 120.0, 60.0, 35.0]

# .copy() makes a real, SEPARATE list (Lesson 5, section 5.11).
# "new_plan = monthly_costs" would NOT copy anything: it gives the SAME
# list a second name. Then cutting food in new_plan would also cut it in
# monthly_costs, both would print [450.0, 100.0, 60.0, 35.0], and the
# "current plan" would be lost.
new_plan = monthly_costs.copy()

cut_food = float(input("Cut food by: £"))

# Change food (position 1) in the COPY only
new_plan[1] = new_plan[1] - cut_food

print(f"Current plan: {monthly_costs}")
print(f"New plan: {new_plan}")

current_total = sum(monthly_costs)
new_total = sum(new_plan)
print(f"Current total: £{current_total:.2f}")
print(f"New total: £{new_total:.2f}")

# Worked out from the two lists, so it is always right even if more changes are added
print(f"Monthly saving: £{current_total - new_total:.2f}")
