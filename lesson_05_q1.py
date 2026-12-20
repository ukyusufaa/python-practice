# Lesson 5, Question 1: Phone top-ups
# Mark: 100/100
# Shows the first or last top-up from a list, as the user chooses.

# A list of this month's 4 top-ups, in order (Lesson 5, section 5.1)
top_ups = [10.0, 15.0, 20.0, 5.5]

print(top_ups)

# Clean the answer so extra spaces and capital letters don't matter (Lesson 2, section 2.4)
choice = input("Which top-up do you want to see? (first/last): ").strip().lower()

if choice == "first":
    # Position 0 is always the first item, because Python counts from 0
    print(f"First top-up: £{top_ups[0]:.2f}")
else:
    # -1 counts back from the end, so it is always the last item,
    # however many items the list has
    print(f"Last top-up: £{top_ups[-1]:.2f}")
