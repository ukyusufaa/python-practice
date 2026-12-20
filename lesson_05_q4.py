# Lesson 5, Question 4: Approved payees
# Mark: 98/100
# Checks whether the payee the user types is on the approved payee list.

# The approved payees, written exactly as the bank stores them (Lesson 5, section 5.1)
payees = ["Tesco", "British Gas", "Council Tax", "Netflix"]

# len() counts the list, so this stays right if a payee is added or removed (Lesson 5, section 5.4)
print(f"You have {len(payees)} approved payees.")

# "in" only matches if the text is EXACTLY the same, letter for letter.
# " british gas " is not the same as "British Gas", so clean the answer first:
# .strip() removes the spaces at the ends, .title() gives each word a capital letter.
answer = input("Who do you want to pay? ").strip().title()

if answer in payees:
    print(f"{answer} is an approved payee. Payment can go ahead.")
else:
    print(f"{answer} is not an approved payee. Payment blocked.")
