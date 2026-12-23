students = [
    ("Moin", 88),
    ("Aman", 95),
    ("Rehan", 72),
    ("Rahul", 85)
]

# Sort students by marks (highest first)
students.sort(key=lambda student: student[1], reverse=True)

print(students)
