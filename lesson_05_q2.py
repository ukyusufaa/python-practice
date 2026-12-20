# Lesson 5, Question 2: The bank queue
# Mark: 98/100
# Shows the first and last person in a queue, then the person at a position the user chooses.

# The 5 customers in the queue, in order (Lesson 5, section 5.1)
queue = ["Aisha", "Omar", "Bilal", "Sara", "Yusuf"]

# Position 0 is always the first item (Lesson 5, section 5.2)
print(f"First in the queue: {queue[0]}")

# Python counts positions from 0, so 5 people sit at positions 0, 1, 2, 3, 4.
# The last position is always one less than the number of people: 5 - 1 = 4.
print(f"Last in the queue: {queue[len(queue) - 1]}")

# input() always gives text, so turn it into a whole number
# before using it as a position (Lesson 1, section 1.6)
text_position = input("Enter a position number (0 to 4): ").strip()
position = int(text_position)

print(f"Position {position} is: {queue[position]}")
