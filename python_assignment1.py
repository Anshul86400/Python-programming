""" Write a program that asks the user for their name and age, then prints a
sentence like """
name = "Anshul Pawar"
age = 19
print("Hello", name + ",","you are", age, "years old!")

""" input from usr and add sub multi and divide
a = float(input("enter a: "))
b = float(input("enter b: "))
print("sum= ", a+b)
print("sub= ", a-b)
print("product= ", a*b)
print("division= ", a/b) """


"""Ask the user to enter two integers and one float. Convert them all to floats
and print their average.

a = int(input("enter a: "))
b = int(input("enter b: "))
c = float(input("enter c: "))

avg= (a+b+c)/2
print("Average:- ",avg)
"""


"""
num = "45"
print(int(num), type(int(num)))
print(float(num), type(float(num)))
print(str(num), type(str(num)))
"""


"""write a program to swap no.

a = input("Enter a:- ")
b = input("Enter b:- ")
c=b
b=a
print("value of a after swap:- ",c )
print("value of b after swap:- ",b )
"""

""" Ask the user for a temperature in Celsius (string input). Convert it to float ,
then calculate and print temperature in Fahrenheit.
a = input("Enter yemperature in celsius:- ")
b = float(a)

fehr = (b+(9/5))+32

print("temperature in fahrenheit:- ", fehr)


# Take the radius (r) as user input and print the area.
r = float(input("Enter radius:- "))
area = 3.14*(r**2)
print("Area is:- ",area)


#Simple intrest
P = float(input("Enter principle:- "))
R = float(input("Enter rate:- "))
T = float(input("Enter time:- "))

SI = (P*R*T)/100
print("Simple Intrest is:- ", SI)
"""

n = float(input("Enter any number:- "))
c = int(n)
b = n - c
print("Integer part is:- ", c , "Fraction part is:- ", b)