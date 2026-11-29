"""
word="python"
print(len(word))

word1="python"
word2="language"
print(word1 + " " + word2)

word="python"
print(word[2])

word="python"
for ch in word:
    print(ch)

word="python"
print(word[2:4])
print(word[-4:-2])

#format of string
a= 5
b = 10
sum = a + b
# normal formatting
print("Sum is {}".format(sum))
print("language is {}".format("python"))
print("sum of {} & {} is {}".format(a,b,sum))

# index based formatting
print("sum of {1} & {0} is {2}".format(a,b,sum))

# value based formatting 
print("value  of variable {a} & {b}".format(a=5,b=4))

#F-string
a= 5
b = 10
print(f"Sum of {a} & {b} is {a + b}")
print(f"avg of {a} & {b} is {(a + b)/2}")

#list
marks = [99,58,89,77,55]
print(marks)
print(len(marks))    # 5
print(marks[4])   #55
marks[2] = 101
print(marks)
print(type(marks))
marks = [99,58,89,77,55,"sak",100.99]
print(type(marks)) 

# slicing in list
marks = [99,58,89,77,55]
print(marks[0:5])
print(marks[1:3])
marks = [99,58,89,77,55,"sak",100.99]
print(marks[2:6])
print(marks[-5:-1])

#methods
num = [1,2,3]
num.append(4)
print(num)

num.insert(1,5)
print(num)

num.sort()
print(num)

num.sort(reverse=True)
print(num)

a = [7,9,5,6,8,4,1]
a.reverse()
print(a)

#Loops in list
n = [0,1,2,3,4,5,6,7,8,9,8,7,6,5,4,3,2,1,0]
for val in n:
    print(val) 

nums=[1,2,3,10,4]
x=10
idx=0

for val in nums:
    if(val==x):
        print(f"{x} found at idx={idx}")
        break
    idx+=1

#tuples
tup = (1,2,3,'e','r')
print(tup[2])
print(tup)
# print(tup[2]) = 10 can't write
tup = (1,)
print(type(tup))
tup = (1,2,3,'e','r')
print(tup[1:4])

tup = (1,2,3,4,5)
for val in tup:
    print(val)

tup = (1,2,3,4,5)
sum = 0
for i in tup:
    sum+=i
print(sum)

#Methods in tuples
tup = (1,2,3,4,5,1,5,2,1,1)
print(tup.index(1))
print(tup.count(1))

#Dictionary
info = {
    "name" : "Anshul",
    "cgpa" : 9.2,
    "subject" : ["math","science"],
    3.14:123
}
print(info)
print(type(info))
print(info["name"])
info["cgpa"] = 9.8
print(info["cgpa"]) 
#Methods
info = {
    "name" : "Anshul",
    "cgpa" : 9.2,
    "subject" : ["math","science"],
    3.14:123
}
print(info.keys())

dict_key = info.keys()
print(dict_key)
dict_key = list(info.keys())
print(type(dict_key))
print(dict_key.values())
info = {
    "name" : "Anshul",
    "cgpa" : 9.2,
    "subject" : ["math","science"],
    3.14:123
}

print(info.values())
print(info.items())
print(info.get("cgpa"))

# print(info["cgpa2"])  gives error for this
# print("end of code")  this code not give due to error
print(info.get("cgpa2"))
print("end of code")

info.update({
    "city" : "Delhi"
})
print(info)

# sets
s = {1,2,2,2,3}
print(type(s))
print(len(s))
s.add(5)
print(s)
empty_set = {}
empty_sets = set()
print(type(empty_set))
print(type(empty_sets))

s.remove(1)
print(s)

s.clear()
print(s)

s = {1,2,2,2,3}
print(s)
s.pop()
print(s)


s1 = {1,2,2,2,3,4}
s2 = {1,3,5,4,2,6}
s1.union(s2)
print(s1.union(s2))
s1.intersection(s2)
print(s1.intersection(s2))

info = [
    ("Alice","Math"),
    ("Bob","Sciencce"),
    ("Alice","Science"),
    ("Charlie","Math"),
    ("Bob","Math"),
    ("Alice","English"),
    ("Charlie","English"),
]

unique_cources = set()
for tup in info:                 # for name,course in info:
    unique_cources.add(tup[1])       # print(name,course)

print(unique_cources) # set


for name,course in info:
    if(course == "English"):
        print(name)"""

info = [
    ("Alice","Math"),
    ("Bob","Sciencce"),
    ("Alice","Science"),
    ("Charlie","Math"),
    ("Bob","Math"),
    ("Alice","English"),
    ("Charlie","English"),
]
dict = {}
for name,course in info:
    if(dict.get(name) == None):
        dict.update({name: set()})
        dict[name].add(course)
    else:
        dict[name].add(course)
print(dict)
