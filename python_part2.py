# if else condition
""" age = 21
if age >= 18:
    print("You can vote")
else:
    print("You cant vote")

colour = input("Enter colour:-")

if colour == "red":
    print("Stop")
elif colour == "Green":
    print("Go")
elif colour == "Yellow":
    print("Look")
else:
    print("Wrong colour for traffic lights") 

age = int(input("Enter your age:-"))

if age < 13:
    print("baccha he re tu")
elif 13 <= age < 18:   # 13 <= age and age < 18:
    print("teenager")
else:
    print("jawan ho gaya londa")


user_name = input("Enter User name:- ")
password = input("Enter your password:- ")

if user_name == "amdin" and password == "pass":
    print("LOGIN Successful!")
elif user_name != "admin":
    print("User Name is wrong")
elif password != "pass":
    print("Password is wrong")
else:
    print("Both are wrong")


num = int(input("Enter number:-"))

if num%5 == 0 :
    print("number is divisible by 5")
else:
    print("number is not divisible by 5")

# odd or even
num = int(input("Enter number:-"))

if num%2 == 0 :
    print("number is prime")
else:
    print("number is odd")

# Nesting
user_name = input("Enter User name:- ")
password = input("Enter your password:- ")

if user_name == "amdin" and password == "pass":
    print("LOGIN Successful!")
else:
    if user_name != "admin":
        print("wrong user name")
    else:
        print("wrong password")

# Match case 
colour = input("Enter the colour:-")

match colour:
    case "Green":
        print("Go")
    case "Red":
        print("Stop")
    case "Yellow":
        print("Look")
    case _:
        print("Wrong Colour")

# infinite loop
while True:
    print("hello world")

# while loop
count = 1
while count <= 5:
    print("Hello World", count)
    count += 1

print("After oop count = ",count) 

i = 1
while i<=5 :
    print(i)
    i += 1

i = 5
while i>=1 :
    print(i)
    i -= 1

n = int(input("Enter the number:- "))

i = 1
while i<=10 :
    print(n,"*",i,"=",n*i)
    i+=1

# break key word
i = 1
while i<=5:
    print(i)
    if i%6 == 0:
        break
    i+=1
print("outside the loop...")

#continue
n=1
while n<=10:
    if n%3==0:
        n+=1    
        continue
    print(n)
    n+=1

#odd no. without continue
a = 1
while a<=10:
    print(a)
    a+=2

# with continue
a = 1
while a<=10:
    if a%2==0:
        a+=1
        continue
    print(a)
    a+=1

    a = 0
while a<=10:
    a+=1
    if a%2==0:
        continue
    print(a)

#for loop

string = "hello"
for var in string:
    print(var)

#  check word present in string
string = "hello"
if 'o' in string:
    print("o is exist in string")

for i in range(5):
    print(i)
    print("hello")

#count the number if 'i'
word = "artificial intelligent"

count = 0
for ch in word:
    if ch=='i':
        count+=1
print("counr of i = ",count)

# print vovel count of a given string.
word = "artificial"
num = 0
for char in word:
    if (char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u'):
        num +=1
print(num)

# Range
for i in range(5):
    print(i)

for i in range(1,5):
    print(i)

for i in range(1,10,2):
    print(i)

for i in range(10,1,-2):
    print(i)

i = int(input("Enter number:- "))
count=0
for n in range(1,i+1):
    count=(count+n) # count += n
print(count)

# Function
def hello():
    print("hello")

hello() # function call


def sum(a,b):
    s = a + b
    return s
ans =  sum(3,4)
print(ans)


# average value
a = float(input("enter a:-"))
b = float(input("enter b:-"))
c = float(input("enter c:-"))

def avg(x,y,z):
    s = (x+y+z)/2
    return s

avg(a,b,c)
print("Average of a,b,c is:- ",avg(a,b,c))

def sum (a,b=1):
    return a+b
print(sum(5))
"""
# lambda function 
sum = lambda a,b: a+b
print(sum(4,5))

# factorial of a number
a = int(input("Enter a number:- "))

def calc_factorial(n):
    fact = 1
    for i in range(1,n+1):
     fact=fact*i
    return fact
print("Factorial of a number is:- ",calc_factorial(a))