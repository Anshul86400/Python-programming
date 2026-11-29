"""n = int(input("Enter number:- "))
i=1
while i <= 10:
    print(n,"*",i,"=",n*i)
    i+=1

n=0
while n<=10:
    if n%2==0:
        n+=1
        continue;

    print(n)
    n+=1

word = input("Enter any word:- ")
count=0
for i in word:
    if(i=="a" or i=="e" or i=="i" or i=="0" or i=="u"):
        count+=1
print(count)
"""

n = int(input("Enter number:- "))
add = 0
for i in range(1,n+1):
    add = add+i
    i+=1
print(add)