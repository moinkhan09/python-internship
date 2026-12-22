class Employee:
    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary > self.__salary:
            self.__salary = new_salary
            print("Salary increased successfully.")
        else:
            print("Salary cannot be decreased.")


emp1 = Employee(25000)

print("Current salary:", emp1.get_salary())

emp1.set_salary(30000)
print("Updated salary:", emp1.get_salary())

emp1.set_salary(20000)
print("Final salary:", emp1.get_salary())
