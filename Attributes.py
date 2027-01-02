class Student:
    college_name = "ABC College" # class variable

    def __init__(self, name, cgpa):
        self.name = name
        self.cgpa = cgpa

stu1 = Student("Akanksha", 9.0)

print(stu1.name)
print(Student.college_name)