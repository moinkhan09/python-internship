students = {
    "Rahul": 85,
    "Amit": 70,
    "Priya": 92,
    "Neha": 65,
    "Karan": 78
}

result = {name: marks for name, marks in students.items() if marks > 75}

print(result)
