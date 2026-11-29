"""
# final tax rate 
salary = int(input("Enter your salary:- "))
if salary < 30000:
    tax_rate = 5
elif salary > 30000 and salary <= 70000:
    tax_rate = 15
else:
    tax_rate = 25
print("your final tax rate is;- ",tax_rate,"%")

#function for even
a = int(input("Enter a:- "))
b = int(input("Enter b:- "))

def num(x,y):
    for i in range(x,y+1):
        if i%2==0:
            print(i)
num(a,b)

# function for print all digit of number
def num(n):
    for i in n:
        print(i)

a = input("Enter a number:- ") # not put int because in is for string
num(a)

# count the digit of number
def num(n):
    count = 0
    for i in n:      # here i store the digits of numbers
        count +=1
    return count
a = input("Enter the number:- ")
c = num(a)
print("Total digits in number are:- ",c)


#sum of n numbers
def sum(n):
    count = 0
    i=1
    while i <= n:
        count += i
        i+=1
    return count
a = int(input("Enter number:- "))
b = sum(a)
print("Sum:- ",b)

#som of digits of a number
def sum(n):
    add = 0
    y = n
    while y>0:
        x = y%10
        add = add + x
        y = int(y/10)
    return add

    
    
a = int(input("Enter number:- "))
b = sum(a)
print("Sum:- ",b)   # good 

#Write a program to print all numbers from 1 to 100 that are divisible by both 3 and 5


for i in range(1,101):
    if i%3==0 and i%5==0:
        print(i)

# this is solve by infinite loop of while which state that is cindition is trur of always then it is infinite
while True:
    number = input("Enter the the number:- ")
    if number == "Quit":
        break

    number = float(number)
    if number > 0:
        print(number,"is positive")
    elif number == 0:
        print(" It is neutral")
    else:
        print(number,"is negative")
    

#Calculator
def  calculator(a,b,operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return  a * b
    elif operation == "/":
        return a / b

x = float(input("Enter the value of x:- "))
y = float(input("Enter the value of y:- "))
operation = input("Enter the operation:0- ")
calculator(x,y,operation)
print(calculator(x,y,operation))


# prime numbers

def is_prime(n):

    if n<2:
        return False
    
    for i in range(2,n):
        if n%i==0:
            return False
    
    return True

a = int(input("Enter the number:- "))
is_prime(a)
print(is_prime(a))
"""
# Number guessing game
def guess():
    secret = 58

    while True:
        n = int(input("Guess the number:- "))
        if n < secret:
            print("Too low")
        elif n > secret:
            print("Too high")
        elif n == secret:
            print("Correct")
            break;

guess()
