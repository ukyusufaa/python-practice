# Lesson 5, Question 19: Amounts on one line
# Mark: 97/100
# Lets the user type several amounts on one line, then splits, cleans, converts and reports them.

# split(",") cuts the text at every comma and gives back a LIST of pieces (Lesson 5, section 5.13)
pieces = input("Enter amounts separated by commas: ").split(",")

cleaned = []   # the tidied TEXT of each piece, for display
amounts = []   # the NUMBERS, for the maths

for piece in pieces:
    tidy = piece.strip()          # remove spaces at both ends, e.g. " 15.50" -> "15.50"
    cleaned.append(tidy)          # keep the text version
    amounts.append(float(tidy))   # and the number version

# Every piece from split() is TEXT, even if it looks like a number.
# sum(pieces) or sum(cleaned) would crash with a TypeError, because sum()
# can't add up strings. That's why each piece is converted with float() first.

# These run ONCE, after the loop, when both lists are complete
print(f"You entered: {' | '.join(cleaned)}")   # join() glues the text pieces with " | " between them
print(f"Count: {len(amounts)}")
print(f"Total: £{sum(amounts):.2f}")
print(f"Biggest: £{max(amounts):.2f}")
