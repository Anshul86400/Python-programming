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
a **= 10  # a^10  """
"""
num = 10
num **=5
print("num :",num) """

# logical operators (not,and,or)
""" not- reverse   (not true = false)
    and- give true when both values are true
    or- dono value ya dono me se koi bhi ek true ho to true print hoga
"""
"""
print(not True)  # False
print(not False)  # True

a=50
b=30
print(not (a>b))  # real-True due to not it is false

val1=True
val2=True
print(" or oprrator 1st -",val1 or val2)
print(" and oprrator-",val1 and val2)

val1=False
val2=True
print(" or oprrator 2nd -",val1 or val2)
print(" and oprrator-",val1 and val2)

val1=False
val2=False
print(" or oprrator 3rd -",val1 or val2)
print(" and oprrator-",val1 and val2)

print(" or oprrator 4th -",(a==b) and (a>b))
"""
"""
# type conversion
# 1. conversion- isme python automatic int ko float me convert kar dega
a=2
b=4.25

sum = a + b  # jab int value float se sum ho to int automatic float me convert ho 
             # kyuki int ki superior value float hoti he (int is type of float)
print("Sum :- ",sum)             # 2.0 + 6.25

# type casting - isme hame manually variable ka type badalna padta he

a = "2"  #" " isme valriable likege to vo string me convert ho jayrgi
b = 4.25

c = int(a)  # int( ) isme kuch bhi variable likho vo int me convert ho jayegi
            # float( )
            # str( ) to convert into string
sum = c + b  # c vo he jisme a string se int me convert ho  gai he
print("Sum :- ",sum)
"""

# input and output

# input( ) is use to take input from user
name = input("entre your name :- ")   # without int( ) or float() or other data type it considered string bhale vo 99.99 ya 99 ho vo string hoge
print("welcome ",name)
print(type(name),name)
# to defint data type use int() and float()
a = int(input("enter the 1st value :-"))
b =int(input("enter the 2nd value :-"))
sum = a + b
print("Sum :- ",sum)
