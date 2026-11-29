""" print(hello)
character_name = "Anshul"
character_age = "18"
#print("My name is " + character_name + "  amd my age is " + character_age + ".")
print("my name is ", character_name , "and my age is ", character_age)    # , is use to seprate the line or use to add some thing  

name = "anshul"
age = 25
marks = 25.36

# to print the values of variables
print(name)
print(age)
print(marks)

# to know the type of variables
print(type(name))
print(type(age))
print(type(marks))

old = False  # in False and None F and N will be capital 
a = None
print(type(old))
print(type(a)) """

#  """____""" is multipale line comment and # is single line comment
# comments are use to explain the code or what is happening in code
# shortcut of comment first select the code then press  CTRT + /
"""
#   simple calculation of the numbers 
a = 5
b = 3
sum = a+b
diff = a-b
multi = a*b
div = a/b
print(sum)
print(diff)
print(multi)
print(div)  """
"""
# arithmetic operators
a = 10
b = 5

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)  # % is modules use to find reminder
print(a ** b)  # ** this is power operator a^b   """
"""
# operations in pythons
#  1.  relational operators

a = 50
b = 20
print(a == b)    # == represent a is equal to b    {Flase}
print(a != b)    # != represent a is not equal to b  {True}
print(a > b)     # greater then   {True}
print(a >= b)    # greater or equal to   {True}
print(a < b)     # less then    {False}
print(a <= b)    # less or equal to      {False}    """
# 2.  assignment operators
""" = is assignment operator which means a = 50  then the value of a is 50
or 50 is assign to a """
"""
a = 5
a = a + 5
a += 10   # += is represent the value of a is aad in 10 
print("a = ", a)
a -= 10   # -= represent a-10
a *= 10   # a*10
a /= 10   # a/10
a %= 10   # a%10
a **= 10  # a^10  
 # Type casting
ans1 = int(5 + 10.0)  # casting
ans2 = 5 + 10.0 # automatic conversion
print(ans1, type(ans1))
print(ans2, type(ans2))
val = bool(123)
print(val, type(val))  
# input
x= input("enter the value of x: ")
print(x)
a= input("enter a: ")  # by defult it is string 
b= input("enter b: ")

sum= a + b
print(sum)   """

# wap to print the average of two no.
a= int(input("enter a: "))
b= int(input("enter b: "))

avg= (a+b)/2
print("Average is:- ", avg)