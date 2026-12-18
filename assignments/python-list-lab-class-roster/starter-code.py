# Python List Lab: Class Roster

roster = ["Alex", "Jordan", "Sam"]


def add_student(roster, name):
    # Add name to the roster and return the updated roster
    pass


def find_student(roster, name):
    # Return True if name is in the roster, otherwise return False
    pass


def update_student(roster, old_name, new_name):
    # Replace old_name with new_name if old_name exists
    pass


def summarize_roster(roster):
    # Print the number of students, then print each name on its own line
    pass


# Add a student
roster = add_student(roster, "Taylor")

# Search for a student
print("Jordan is enrolled:", find_student(roster, "Jordan"))

# Update a student
update_student(roster, "Sam", "Samantha")

# Print a summary
summarize_roster(roster)
