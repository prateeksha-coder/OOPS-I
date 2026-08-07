# Class Definition
class Student:

    # Class Variable (Shared by all objects)
    school = "ABC Public School"

    # Constructor
    def __init__(self, name, age):
        # Instance Variables (Unique for each object)
        self.name = name
        self.age = age

    # Method
    def display(self):
        print("Name   :", self.name)
        print("Age    :", self.age)
        print("School :", Student.school)
        print()

# Creating Objects
student1 = Student("Alice", 15)
student2 = Student("Bob", 16)

# Calling Methods
student1.display()
student2.display()