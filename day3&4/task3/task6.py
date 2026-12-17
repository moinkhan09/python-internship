employees = {
    "Rahul": "HR",
    "Priya": "IT",
    "Amit": "Sales",
    "Neha": "Finance"
}

removed = employees.pop("Priya", "Not Found")
print("Removed:", removed)

if "Amit" in employees:
    del employees["Amit"]

print("After deletion:", employees)

employees.pop("John", "Not Found")

if "John" in employees:
    del employees["John"]

print("Final Dictionary:", employees)
