# for loop :

# 1)
num = int(input("enter the number :-"))
fact = 1
for i in range(1,num+1):
    fact = fact * i
print("fact =",fact)

# 2)
#lets print table :
n = int(input("which table you want ?"))
for i in range(n , (n * 10)+1 , n):
    print(i)

# 3)
a = "mahi jasani"
for i in range(1,9):
    if i==7:
        continue
    else:
        print(a[i])

# 4)
for i in range(1,12):
    if i == 10:
        continue
    else:
        print(i)
     
# 5)
n = int(input("entter the number :-"))

for i in range(1,11):
    print(f"{n}  * {i} = {n*i}")

# 6)
sum = 0
for i in range(1,n+1):
    sum = sum + i
print(f"your sum is {sum}")

# 7)
n = int(input("enter the number :-"))
fact = 1
for i in range (1,n+1):
   fact = fact * i
print(f"your fact is {fact}")

# 8)
expre = int(input("enter the expe :-"))
salary = int(input("enter the salary:-"))

if expre > 5:
    bonus = salary * 0.20

elif expre > 3 and expre < 5:
    bonus = salary * 0.10

else:
    bonus = salary * 0.05

print("bonus=",bonus)

salary = salary + bonus 
print("salary =",salary)

# 9)
# Find the sum of numbers from 1 to 100.
sum=0

for i in range(1,101):

    sum=sum+i

print(sum)

# 10)
# Take a number n from the user and print numbers from 1 to n.

number = int(input("enter the number :-"))
for i in range(1,number+1):
    print(i)

# 11)
# Generate the multiplication table of a given number.
number = int(input("enter the number :-"))
for i in range(1,11):
    print(f"{number} * {i} = {number*i}")

# 12)
# Print all elements of a list using a loop.
number = [1,3,4,5,6,3,7,8]
for i in number:
    print(i)

# 13)
# Print each character of a string on a new line.
a = ("hellomahi")
for i in a:
    print(i)

# 14)
# Count how many even numbers exist between 1 and 100.
number_even = 0
number_odd = 0

for i in range(1,101):

    if i % 2 == 0:
        number_even=number_even+1

    else:
        number_odd=number_odd+1

print(number_even)
print(number_odd)

# 15)
# Take 5 numbers as input and find their sum.
total= 0

for i in range(5):

    number= int(input("enter thenumber :-"))

    total = total + number

print(total)

# 16)      
# Reverse a number (e.g., 1234 → 4321).
number = input("Enter a number: ")

reverse = ""

for i in number:
    reverse = i + reverse

print("Reversed number =", reverse)

# 17)
# Print squares of numbers from 1 to 10.
number = int(input("enter the number :-"))
for i in range(1,n+1):
    print(i*i)

# 18)
# Print cubes of numbers from 1 to 10.
n = int(input("enter the number :-"))

for i in range(1,n+1):

    print(i*i*i)

# 19)
# Find the sum of numbers from 1 to N.
a = int(input("enter the number :- "))

sum = 0

for i in range(1,a+1):
    sum = sum + a
    print(sum)

# 20)
# Find the average of N numbers.

a = int(input("enter the number :- "))

sum = 0

for i in range(1,a+1):

    sum = sum + i
    ave = sum / a
    print("sum =",sum)
    print("ave=",ave)

# 21)
# Count the digits in a number (using for loop and string).
n = input("enter the number :-")

number = 0

for i in n:

    number = number + 1 
    print("number =",number)
    
# 22)
n = input("Enter the number: ")

count = 0

for i in n:
    count += 1

print("Number of digits =", count)


# Medium Level

# 23)
# Reverse a number.
number = input("enter the number :-")
rev = " "
for i in number:
    rev = i + rev
    print(rev)
    
# 24)
# Check whether a number is a palindrome.
number = int(input("enter the number :-"))
pal = ""

for i in pal:
    pal = i + pal


if number == pal:
    print(f"it is palidrome number {pal}")
else:
    print(f"it is not  palidrome number {pal}")

# 25)
a = input("enter the number :")
print(type(a))
for i in a:
    b = int(a)
print(type(b))

# 26)
n = input("enter the number :-")

extra = 0

for i in n:
    sum = int(i) ** 3
    extra = sum + extra
print(extra)

if  extra == int(n):

    print("it is armanstrong")

else:

    print("it is not armanstrong")

# 27)
# Easy Prime Number Code

n = int(input("Enter a number: "))

count = 0

for i in range(1, n + 1):
    if n % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not Prime Number")

# 28)
# Print Fibonacci series up to N terms.

n = int(input("enter the number:-")) # 0 1 1 2 3 5 8
a = 0
b = 1

for i in range(1,n+1):

    c = a + b
    a = b
    b = c
    print(a,end=" ")

# 29)
# Find the sum of all even numbers between 1 and N.
n = int(input("enter the number :-"))

sum = 0

for i in range(2,n+1,2):

    print(i)
    sum = sum + i
    print("sum :-",sum)

# 30)
# Find the sum of all odd numbers between 1 and N.
n = int(input("enter the number :-"))

sum = 0

for i in range(1,n+1,2):
    print(i)
    sum = sum + i
print("sum :-",sum)

# 31)
# Count vowels in a string.
name = "mahi"

count = 0

for i in name:

    if i in "aeiou":
        count=count+1
    print(count)

# 32)
n = int(input("enter the number :-"))

count = 0

for i in range(1,n+1):

    if n % i == 0:

        count+=1

    print(count)

if count == 2:

    print("it is prime")

else:

    print("it is not prime")

# 33)
n = int(input("enter the number :-"))

for i in range(1,n+1):
 
 s = str(i)

extra = 0

for i in s:

    total = int(i) ** len(s)
    extra = total + extra

if extra ==  s:

    print("it is armstrong")

else:

    print("it is not armstrong")
    
# 34)
n = input("enter the name:-")

count = 0

for i in n:

    count = count + 1

print(count)

# 35)
n = int(input("enter the number :-"))

for i in range(1,n+1):
        print(sum(range(1,n+1)))
        ave = sum // n
print(ave)

# 36)
n = int(input("enter the number :-"))

for i in range(1,n+1):
  
  for j in range(1,n+1):
   
   print(j,end="")

  print("")

# 37)

n = int(input("enter the number :-"))

for i in range(1,n+1):
  
  for j in range(1,i+1):
   
   print(chr(64+i),end="")

  print("")

# 38)
n = int(input("enter the number:="))

num = 1

for i in range(1,n+1):
  
  for j in range(1,i+1):

    print(num,end="")

    num = num  + 1
    
  print("")

