employees = ["Fayan", "Aamir", "Adanan", "Hassan"]

salaries = [25000, 30000, 35000, 28000]

# Combine names and salaries
for name, salary in zip(employees, salaries):
    print(name, "Salary:", salary)
