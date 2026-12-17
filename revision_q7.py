# Revision Question 7 - Exam grades
# Asks for 4 students' names and marks (0-100), prints each grade,
# then how many passed and the average mark.

number_of_students = 4

total_marks = 0
pass_count = 0

for number in range(1, number_of_students + 1):
    # .strip() turns a name of only spaces into "" (empty),
    # so the blank check below catches it. Without strip, "   " would be accepted.
    student_name = input(f"Student {number} name: ").strip().title()
    while student_name == "":
        print("Name cannot be blank.")
        student_name = input(f"Student {number} name: ").strip().title()

    student_mark = int(input(f"Student {number} mark: "))
    while student_mark < 0 or student_mark > 100:
        print("Mark must be between 0 and 100.")
        student_mark = int(input(f"Student {number} mark: "))

    # Highest grade first: elif stops at the first True check.
    # If >= 40 came first, a mark of 72 would match it and get "Pass".
    if student_mark >= 70:
        grade = "Distinction"
    elif student_mark >= 55:
        grade = "Merit"
    elif student_mark >= 40:
        grade = "Pass"
    else:
        grade = "Fail"

    print(f"{student_name}: {student_mark} - {grade}")

    if student_mark >= 40:
        pass_count += 1
    total_marks += student_mark

# Divide by the variable, not 4, so it stays right if the number of students changes.
average = total_marks / number_of_students

print(f"Students passed: {pass_count}")
print(f"Average mark: {average:.1f}")
