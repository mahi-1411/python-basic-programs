# while loop :=

# 1)
# Print numbers from 1 to 10.

a = 0

while a < 11:

    print(a)
    a+=1

# 2)
# Print numbers from 10 to 1.

i = 10

while i >= 1:

    print(i)
    i = i - 1

# 3)
# Print all even numbers from 1 to 20.

i = 2

while i <=20:

    print(i)
    i = i + 2

# 4)
# Print all odd numbers from 1 to 20.

i = 1

while i <=20:

    print(i)
    i = i + 2

# 5)
# Find the sum of numbers from 1 to N.
n = int(input("enter the number :-"))

i = 1
sum = 0

while i <=n:

    sum = sum + i
    i+=1

print("sum",sum)

# 6)
# Find the factorial of a number.
n = int(input("enter the number :-"))

i = 1
fact = 1

while i <= n:

    fact = fact * i
    i+=1 

print("fact",fact)
  
# 7)
# Count the digits in a number.
n = input("enter the number :-")

i = 1
count = 0

while i <=len(n):

    count = count + 1
    i+=1

print(count)

# 8)
# # Reverse a number.
n = input("enter the number :-")

i = len(n) - 1

rev = ""

while i >= 0:
    
    rev = rev + n[i]
    i-= 1
print(rev)
