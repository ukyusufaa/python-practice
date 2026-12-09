# Lesson 4: Loops
# PAIR 3 (9 Dec 2026): Q5 98/100, Q6 100/100


# ---------------------------------------------------------------
# Question 5: Savings interest year by year (98/100)
#
# Notes used: Lesson 1, 1.3, 1.6, 1.7 | Lesson 2, 2.7 | Lesson 3, 3.2, 3.3 |
#             Lesson 4, 4.3, 4.6, 4.7
#
# A savings account pays 3% interest once a year.
# Ask for the starting balance and how many years to save for.
# For each year: work out that year's interest (3% of the balance at
# the start of the year), add it to the balance, and print the year,
# the interest and the new balance.
# After the last year, print the total interest, the final balance,
# and how many years the interest was £32.00 or more.
#
# Test inputs: 1000, 4
#
# Expected output:
#   Starting balance: £1000
#   Number of years: 4
#   Year 1: interest £30.00, balance £1030.00
#   Year 2: interest £30.90, balance £1060.90
#   Year 3: interest £31.83, balance £1092.73
#   Year 4: interest £32.78, balance £1125.51
#   Total interest: £125.51
#   Final balance: £1125.51
#   Years with £32.00 or more interest: 1
# ---------------------------------------------------------------
interest_rate = 0.03    # 3% as a decimal
total_interest = 0
big_interest_years = 0

balance = float(input("Starting balance: £"))
# int, not float: years are whole numbers, and range() only accepts an int
years_to_save = int(input("Number of years: "))

# A for loop fits because the number of years is known before the loop starts
for year in range(1, years_to_save + 1):
    interest_added = balance * interest_rate   # worked out BEFORE the balance changes
    balance += interest_added
    total_interest += interest_added
    print(f"Year {year}: interest £{interest_added:.2f}, balance £{balance:.2f}")

    if interest_added >= 32.00:
        big_interest_years += 1

print(f"Total interest: £{total_interest:.2f}")
print(f"Final balance: £{balance:.2f}")
print(f"Years with £32.00 or more interest: {big_interest_years}")


# ---------------------------------------------------------------
# Question 6: Sort code checker (100/100)
#
# Notes used: Lesson 1, 1.4 | Lesson 2, 2.2, 2.4, 2.5 | Lesson 3, 3.4, 3.6 |
#             Lesson 4, 4.4, 4.7
#
# Keep asking for sort codes until q (spaces at the ends removed).
# Valid only if ALL are true:
#   - exactly 8 characters long
#   - positions 2 and 5 are dashes
#   - with the dashes removed, everything left is digits
# Valid: print it with the dashes removed. Invalid: show the correct format.
# On q, print how many were valid and how many were invalid.
#
# Test inputs: 12-34-56, space 40-11-62 space, 123456, 12-3a-56, 12 34 56, Q
#
# Expected output:
#   Sort code (or q to quit): 12-34-56
#   Valid sort code: 123456
#   Sort code (or q to quit):  40-11-62
#   Valid sort code: 401162
#   Sort code (or q to quit): 123456
#   Invalid sort code. Use the format 12-34-56.
#   Sort code (or q to quit): 12-3a-56
#   Invalid sort code. Use the format 12-34-56.
#   Sort code (or q to quit): 12 34 56
#   Invalid sort code. Use the format 12-34-56.
#   Sort code (or q to quit): Q
#   Valid: 2
#   Invalid: 3
# ---------------------------------------------------------------
valid_count = 0
invalid_count = 0

while True:
    # Stored as text: it contains dashes, a leading zero must stay,
    # and it is compared, never used in maths
    sort_code = input("Sort code (or q to quit): ").strip().lower()
    if sort_code == "q":
        break
    # "and": every rule must pass for the sort code to be valid.
    # len() is checked first, so the position checks only run on 8-character codes.
    elif (len(sort_code) == 8 and sort_code[2] == "-" and sort_code[5] == "-"
          and sort_code[0:2].isdigit() and sort_code[3:5].isdigit()
          and sort_code[6:8].isdigit()):
        print(f"Valid sort code: {sort_code.replace('-', '')}")
        valid_count += 1
    else:
        print("Invalid sort code. Use the format 12-34-56.")
        invalid_count += 1

print(f"Valid: {valid_count}")
print(f"Invalid: {invalid_count}")
