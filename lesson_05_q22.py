# Lesson 5 - Question 22: Bank queue
# Yusuf Ahmad Ali
# Marked 95/100 (pass) - corrected version

queue = ["Aisha", "Omar", "Bilal"]

while True:
    command = input("Command (next, leave or q): ").strip().lower()
    if command == "q":
        break
    elif command == "next":   # FIX: elif, so all the choices are one if/elif/else chain
        if len(queue) == 0:
            print("No one is waiting.")
        else:
            person = queue.pop(0)   # pop(0) takes out the first person AND gives them back
            print(f"Now serving: {person}")
    elif command == "leave":
        name = input("Name: ").strip().title()
        # Check with in first: remove() crashes with a ValueError if the
        # name isn't in the list, so only remove it when we know it's there
        if name in queue:
            queue.remove(name)
            print(f"{name} has left the queue.")
        else:
            print(f"{name} is not in the queue.")
    else:
        print("Unknown command.")

if len(queue) == 0:
    print("Queue is now empty.")
else:
    # FIX: ", " (comma AND space) goes between the names
    print(f"Still waiting: {', '.join(queue)}")
