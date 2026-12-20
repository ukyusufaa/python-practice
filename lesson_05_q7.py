# Lesson 5, Question 7: Cancel a subscription
# Mark: 95/100
# Removes the subscription the user names, but only if it is really in the list.

subscriptions = ["Netflix", "Spotify", "Gym", "Amazon Prime"]

print(subscriptions)

# Clean the answer so it matches the list exactly: no end spaces,
# capital letter on each word (Lesson 2, section 2.4)
answer = input("Which subscription do you want to cancel? ").strip().title()

# Check with "in" BEFORE removing. remove() crashes with a ValueError
# if the item isn't in the list, so without this check, typing
# "disney plus" would stop the whole program (Lesson 5, section 5.6).
if answer in subscriptions:
    subscriptions.remove(answer)   # removes by VALUE, not by position
    print(f"{answer} cancelled.")
else:
    print(f"{answer} is not one of your subscriptions.")

# Runs either way: shows the list as it is now, and counts it
print(subscriptions)
print(f"You now have {len(subscriptions)} subscriptions.")
