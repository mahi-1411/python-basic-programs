# operator :=

# Easy Level — 10 Questions

# Write a Python program to take two numbers from the user and print their addition.
number1 = int(input("enter the number1 :="))
number2 = int(input("enter the number2 :="))
print(number1 + number2)

# Write a Python program to take two numbers from the user and print their subtraction.
number1 = int(input("enter the number1 :="))
number2 = int(input("enter the number2 :="))
print(number1 - number2)

# Write a Python program to take two numbers from the user and print their multiplication.
number1 = int(input("enter the number1 :="))
number2 = int(input("enter the number2 :="))
print(number1 * number2)

# Write a Python program to take two numbers from the user and print their division.
number1 = int(input("enter the number1 :="))
number2 = int(input("enter the number2 :="))
print(number1 / number2)

# Write a Python program to take two numbers from the user and print their floor division.
number1 = int(input("enter the number1 :="))
number2 = int(input("enter the number2 :="))
print(number1 // number2)

# Write a Python program to take two numbers from the user and print the remainder.
number1 = int(input("enter the number1 :="))
number2 = int(input("enter the number2 :="))
print(number1  % number2)

# Write a Python program to take one number from the user and print its square.
number1 = int(input("enter the number1 :="))
number2 = int(input("enter the number2 :="))
print(number1 * number2)

# Write a Python program to take one number from the user and print its cube.
number1 = int(input("enter the number1 :="))
number2 = int(input("enter the number2 :="))
print(number1 ** number2)

# Write a Python program to take price and quantity from the user and print the total bill.
price = int(input("enter the price :="))
quantity = int(input("enter the quentity :="))
total_bill = price * quantity
print(total_bill)

# Write a Python program to take marks of 3 subjects and print the total marks.
marks1 = int(input("enter the  marks 1 :="))
marks2 = int(input("enter the  marks 2 :="))
marks3 = int(input("enter the  marks 3 :="))
total = marks1 + marks2 + marks3
print(total)

# Intermediate Level — 10 Questions

# Write a Python program to take a number and print its last digit using %.
number = int(input("enter the number :="))
last_digit = number % 10
print("last digit is :=",last_digit)

# Write a Python program to take a number and remove its last digit using //.
number = int(input("enter the number :="))
last_remove = number // 10
print("last remove is :=",last_remove)

# Write a Python program to take a 3-digit number and print its first two digits using //.
number = int(input("enter the number :="))
first_two = number // 10
print("last remove is :=",first_two)

# Write a Python program to take a 3-digit number and print its last digit using %.
number = int(input("enter the number :="))
last_digit = number % 10
print("last digit is :=",last_digit)

# Write a Python program to take a value and add 10 using +=.
value = 20
value +=10
print("vaue is :=",value)

# Write a Python program to take a value and subtract 5 using -=.
value = 30
value -= 5
print("value is :=",value)

# Write a Python program to take a value and multiply it by 3 using *=.
value = 20 
value *= 30
print("value is :=",value)

# Write a Python program to take a value and divide it by 2 using /=.
value = 10 
value /= 40
print("value is :=",value)

# Write a Python program to take two numbers and print all comparison results: >, <, >=, <=, ==, !=.
num1 = 10
num2 = 30

print(num1 > num2)
print(num1 < num2)
print(num1 >= num2)
print(num1 <= num2)
print(num1 == num2)
print(num1 != num2)

# Write a Python program to take a string number input, convert it into integer, and print the result of adding 50.
number = input("enter the number :=")
a = int(number)
print(a)
print(type(a))
a += 50
print(a)

# Hard Level — 10 Questions

# Write a Python program to take a 4-digit number and print its last digit using %.
number = 1243
last_digit = number % 10
print("last digit is :=",last_digit)

# Write a Python program to take a 4-digit number and remove its last digit using //.
number = 1345
last_remove = number // 10
print("remove the last digit is :=",last_remove)

# Write a Python program to take a 4-digit number and print its last two digits using %.
number = 1243
last_digit = number % 100
print("last digit is :=",last_digit)

# Write a Python program to take a 4-digit number and print its first two digits using //.
number = 1345
last_remove = number // 100
print("remove the last digit is :=",last_remove)

# Write a Python program to take a 3-digit number and print the sum of its digits using % and //.
number = 234
first_digit = number // 100
middle_digit = (number // 10) % 10
last_digit = number % 10

sum = first_digit + middle_digit + last_digit

print("total sum is :=",sum) 

# Write a Python program to take a 3-digit number and reverse it using %, //, and arithmetic operators.?
number = 356
last_digit = number % 10
middle_digit = (number // 10) % 10
first_digit = number // 100

reverse_number = (last_digit * 100) + (middle_digit * 10) + first_digit
print("Reverse number is:", reverse_number)

# Write a Python program to take total seconds and convert them into minutes and remaining seconds using // and %.
second = 300
minitues = second // 60
remaing_second = second % 60

print("minitus is :=",minitues)
print("remaing_second is :=",remaing_second)

# Write a Python program to take total minutes and convert them into hours and remaining minutes using // and %.
total_minitus = 180
hours = total_minitus // 60
remaning = total_minitus % 60

print("hours is :=",hours)
print("remaing minitus is :=",remaning)
    
# Write a Python program to solve this expression using operator precedence:
# a + b * c - d / e
a = 10 
b = 30 
c = 40
d = 46
e = 70
print(a + b * c - d // e)

# Write a Python program to take values of a, b, and c, then solve this expression:
# (a + b) * c ** 2  
a = 3
b = 4
c = 6
print((a + b) * c ** 2)   

# Write a program to show the difference between / and // using the same two numbers.
number = 189
number1 = 10
print(number / number1)
print(number // number1)



