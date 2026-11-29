"""#1
word = input("Enter the word:- ")

if (word == word[:-1]):
    print("palindrome")
else:
    print("not palindrome")
#2
number = []
num = int(input("how many numbers:-"))
for i in range(num): # range is use because how many times loop is run or operate
    i = int(input("enter the numbers:-"))
    number.append(i)  # take numbers in list
sum = 0
for x in number:
    sum = sum+x
print("Average:-",sum/len(number))

#3
number1 = []
num1 = int(input("how many numbers in first list:-"))
for i in range(num1): 
    i = int(input("enter the numbers:-"))
    number1.append(i)
print("first list is:- ",number1)
number2 = []
num2 = int(input("how many numbers in second list:-"))
for i in range(num2): 
    i = int(input("enter the numbers:-"))
    number2.append(i)
print("second list is:- ",number2)
result = []
result = number1 + number2
print(result)

#4
touple = ()
touple2 = ()
touple3 = ()
x = int(input("how many numbers:-"))
for i in range(x):
    i = int(input("Enter the numbers:-"))
    touple = touple + (i,)
print(touple)

for a in touple:
    if a%2==0:
         touple2 = touple2 + (a,)
print("evens numbers:- ",touple2)

for x in touple:
    if x%2!=0:
         touple3 = touple3 + (x,)
print("odd numbers:- ",touple3)

"name": input("Enter the name of student:- "),
    "marks":int(input("Enter the marks of student:-"))

#5
dict = {  
}
while True:
    operation = input("Enter opertaion:- ")
    if operation=="A":
        new_student=input("Enter the name of student:- ")
        marks = float(input("Enter the marks:- "))
        dict.update({
            new_student: marks,
        })
        print(dict)
    elif operation=="B":
        name = input("Enter the student name:- ")
        if  dict.get(name) is not None:
            new_marks = float(input("Enter the new marks:- "))
            dict[name] = new_marks
        else :
            print("Student not exict")
        print(dict)
    elif operation=="C":
        name = input("Enter the student name:- ")
        if  dict.get(name) is not None:
            print({name:dict.get(name)})
    elif operation=="D":
        print(dict)
    elif operation == "stop":
        break;
#6
words = ["apple","banana","kiwi","cherry","mango"]
result = {}
for n in words:
    result[n]=len(n)
print(result)

#7
str = input("Enter the string:- ")
space = 0
for i in str:
    if (i==" "):
        space+=1
print("Total spaces are:- ",space)

#8
list1 = []
list2 = [] 
n1 = int(input("Enter the elements in list1:- "))
n2 = int(input("Enter the elements in list2:- "))
for i in range(n1):
    s=int(input("Enter number: "))
    list1.append(s)
for i in range(n2):
    s=int(input("Enter number: "))
    list2.append(s)
print(list1)
print(list2)
s1 = set(list1)
s2 = set(list2)

for a in s1:
    if a in s2:
        print("common element exist")
        break
else:
    print("no common element exist")

#9
list1 = []
n1 = int(input("Enter the elements in list1:- "))
for i in range(n1):
    s=int(input("Enter number: "))
    list1.append(s)
repeated = set()

for i in list1:
    if list1.count(i)>1:
        repeated.add(i)
print(repeated)

#10
str = input("Enter the string:- ")
a = []

sum = 0
for i in str:
    a.append(i)
    sum+=1
print(a)
print("no. of all unique char:- ",sum)
"""