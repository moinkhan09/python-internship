class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def study(self):
        print(self.name, "is studying", self.course)

student = Student("Rahul", 20, "Python")

print("Name:", student.name)
print("Age:", student.age)
print("Course:", student.course)
student.study()
