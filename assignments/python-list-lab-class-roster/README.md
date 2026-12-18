# 📘 Assignment: Python List Lab: Class Roster

## 🎯 Objective

Practice creating and changing Python lists by building a small class roster. You will use loops and functions to add students, find names, update entries, and summarize the roster.

## 📝 Tasks

### 🛠️ Create the Roster

#### Description
Create a list of student names and a function that adds a name to the roster.

#### Requirements
Completed program should:

- Start with a list containing at least three student names
- Define `add_student(roster, name)`
- Add the new name to the list
- Display the complete roster after a student is added

### 🛠️ Search and Update the Roster

#### Description
Write functions that check whether a student is on the roster and change an existing name.

#### Requirements
Completed program should:

- Define `find_student(roster, name)` that returns `True` if the name is present and `False` otherwise
- Define `update_student(roster, old_name, new_name)` that replaces `old_name` with `new_name`
- Only change the roster if `old_name` exists
- Demonstrate one successful search and one updated name

### 🛠️ Summarize the Roster

#### Description
Use a loop to count the students and print a summary of the class roster.

#### Requirements
Completed program should:

- Define `summarize_roster(roster)`
- Print the number of students in the roster
- Print each student name on its own line
- Use a loop instead of printing the list directly

**Stretch goal:** Add a function that returns all student names in alphabetical order without changing the original roster.
