# Day 17: Student Bio by Emmanuel Hing'ndu

# Step 1: Store 5 students as dictionaries in a list
students = [
    {"name": "Emmanuel", "age": 20, "major": "Computer Science"},
    {"name": "Rocky", "age": 21, "major": "Mechanical Engineering"},
    {"name": "Phoebe", "age": 19, "major": "Business Administration"},
    {"name": "Ab", "age": 22, "major": "Mathematics"},
    {"name": "Hing'andu", "age": 20, "major": "Army Commando"}
]

# Step 2: Format and print each student's bio
for student in students:
    print(f"Student Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Major: {student['major']}")
    print("-" * 30)  # Separator for readability or to make it readable ye
