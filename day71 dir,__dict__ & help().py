# Create a Python program that:
# Creates a class named Student.
# Its constructor accepts name, age, and course.
# Stores these three values using self.
# Creates an object named s1 with suitable values.
# Uses dir() to display the available attributes and methods of s1.
# Uses __dict__ to display the object's attributes as a dictionary.
# Uses help() to display documentation about the Student class.
class Student():
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course
s1 = Student("samar",16,"web dev")
print(dir(s1))
print(s1.__dict__)
help(s1)