"""
#oop
# define class
class Student:
    subject = "Python"
    collage = "ABC"
    year = "4th year"
a = 10
stu1 = Student()
stu2 = Student()
print(stu1)   # gives the memory location of stu1
print(stu2) 
print(stu1.subject , stu1.year)

class Student:
    def __init__(self):
        print("constructor was called.....")
stu1 = Student()
stu2 = Student() 
#
class Student:
    def __init__(self,name,cgpa):
       self.name = name  #self.name is value of a perticular student
       self.cgpa = cgpa   

    def get_cgpa(self):
        return self.cgpa #here self is student which is calling it

stu1 = Student("Rahul",5.95)
stu2 = Student("Kunal",9.88) 

print(stu1.get_cgpa())  # () compelsary
print(stu1.name)
print(stu2.name)
print(stu1.cgpa)
print(stu2.cgpa)

print(f"{stu1.name}","has cgpa",stu1.get_cgpa())
"""
# Class and attributes
class Student:
    collage_name = "ABC collage"
    PI = 3.1

    def __init__(self,name,cgpa):
        self.name = name
        self.cgpa = cgpa
        self.PI = 3.14

stu1 = Student("Rahul",9.84)
print(stu1.name) # call by only object like stu1 not Student.name
print(stu1.collage_name) # line 50 and 51 are both same because we can call class directly
print(Student.collage_name)
print(stu1.PI)  # instance
print(Student.PI)  # class
