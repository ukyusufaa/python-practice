# Lesson 2, Day 1: sections 2.1 to 2.5 (strings, indexes, cleaning, checking)
# Result: passed, average 92.0


# ---------------------------------------------------------------
# Question 1 (Lesson 2, sections 2.1 and 2.2)
# customer_name = Sara Malik, account_no = 00981234. Print the first and
# last character of the name, its first 4 characters, its length, and the
# account number masked as **** plus the last 4 digits.
# ---------------------------------------------------------------
customer_name = "Sara Malik"
account_no = "00981234"   # text: keeps the leading zeros

print("First character:", customer_name[0])
print("Last character:", customer_name[-1])
print("First four characters:", customer_name[0:4])   # positions 0, 1, 2, 3 (stops before 4)
print("Total characters:", len(customer_name))       # the space counts too
print("Masked account number:", "****" + account_no[-4:])


# ---------------------------------------------------------------
# Question 2 (Lesson 2, section 2.3)
# name = " sara malik ". A trainee tries name[0] = "S". Let it crash,
# comment on why, then fix the name properly with .strip() and .title().
# ---------------------------------------------------------------
name = " sara malik "
# name[0] = "S"   # TypeError: strings are immutable, you can't change one character

name = name.strip().title()   # make a new tidy string and store it back in the same box
print("Name:", name)


# ---------------------------------------------------------------
# Question 3 (Lesson 2, section 2.4)
# Clean " 20-45-77 " to 6 digits in a new variable, print it and its length.
# Clean " gb " to GB. Ask "Paper statements? (yes/no): " and print the
# cleaned answer. Test input: space, YES, space
# ---------------------------------------------------------------
sort_code = " 20-45-77 "
sort_code_digits = sort_code.strip().replace("-", "")
print("Sort code digits:", sort_code_digits)
print("Length:", len(sort_code_digits))

country = " gb "
country = country.strip().upper()
print("Country:", country)

answer = input("Paper statements? (yes/no): ").strip().lower()
print("Cleaned answer:", answer)


# ---------------------------------------------------------------
# Question 4 (Lesson 2, section 2.5)
# Ask "Mobile number: ". Valid only if 11 characters, all digits and
# starting with 07. Test: 07700900123, 0770090012, 07700 900123
# ---------------------------------------------------------------
mobile_number = input("Mobile number: ").strip()
if len(mobile_number) == 11 and mobile_number.isdigit() and mobile_number.startswith("07"):
    print("Valid mobile number.")
else:
    print("Mobile number must be 11 digits starting with 07.")   # a space in the middle fails .isdigit()


# ---------------------------------------------------------------
# Question 5 (Lesson 2, sections 2.2 and 2.5)
# Ask "Account number: ". If 8 digits, print it masked; otherwise an error.
# Then print its type, with a comment on why it stays that type.
# Test: space, 00981234, space   and   9812345
# ---------------------------------------------------------------
account_number = input("Account number: ").strip()
if len(account_number) == 8 and account_number.isdigit():
    print("Masked account number:", "****" + account_number[-4:])
else:
    print("Account number must be exactly 8 digits.")

print("Account number type:", type(account_number))
# stays a str: int() would drop the leading zeros, and we never do maths with it
