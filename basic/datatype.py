# Write a program to take your age as input and print it.
age = int(input("enter the age :="))
print(age)

# Write a program to take two numbers from the user and print both numbers.
num1 = int(input("enter the number 1 :="))
num2 = int(input("enter the number 2 :="))
print(num1,"\n",num2)

# Write a program to check the data type of a variable.
name = "mahi"
print(type(name))

# Write a program to print this sentence using variables:
name = "My name is Mahi"
print(name)

# Intermediate Level — 10 Questions

# Write a program to take two integer numbers from the user and print their sum.
num1 = int(input("enter the number 1 :="))
num2 = int(input("enter the number 2 :="))
num3 = num1 + num2
print(num3)

# Write a program to take two float numbers from the user and print their total.
num1 = float(input("enter the number 1 :="))
num2 = float(input("enter the number 2 :="))
num3 = num1 + num2
print(num3)

# Write a program to take name, age, and marks from the user and print them using f-string.
name = input("enter the name :=")
age = int(input("enter the age :="))
marks = int(input("enter the marks :="))
print(f"name is {name},age is {age} and marks is  {marks}")

# Write a program to take your birth year and current year, then print your age.
birth_year = int(input("enter the birth_year :="))
current_year = int(input("enter the current_year :="))
age = current_year - birth_year
print(age)

# Write a program to take the price of one product and quantity, then print the total amount.
product_price = int(input("enter the price:="))
qua = int(input("enter the quentity :="))
total = product_price * qua
print(total)

# Write a program to take five subject marks from the user and print the total marks.
m1 = int(input("enter the 1 sub marks :="))
m2= int(input("enter the 2 sub marks :="))
m3 = int(input("enter the 3 sub marks :="))
m4 = int(input("enter the 4 sub marks :="))
m5 = int(input("enter the 5 sub marks :="))
total = m1 + m2 + m3 + m4 + m5
print(total)

# Write a program to take five subject marks and print the average marks.
m1 = int(input("enter the 1 sub marks :="))
m2= int(input("enter the 2 sub marks :="))
m3 = int(input("enter the 3 sub marks :="))
m4 = int(input("enter the 4 sub marks :="))
m5 = int(input("enter the 5 sub marks :="))
total = m1 + m2 + m3 + m4 + m5
ave = total // 5
print(ave)

# Write a program to convert an integer input into float and print its type.
num = int(input("enter the number :="))
num1 = float(num)
print(num1)
print(type(num1))

# Write a program to take a number as string input, convert it into integer, and print its type.
number = input("enter the number :=")
num1 = int(number)
print(num1)
print(type(num1))

# Write a program to take student name, roll number, class, and percentage, then print a student profile.
s_name = input("enter the name :=")
roll_number = int(input("enter the roll no :="))
class_no = int(input("enter the class :="))
percentage = int(input("enter the per :="))

print(f"student name is {s_name},roll number is {roll_number},class number is {class_no},and percentage is {percentage}")

# Hard Level — 10 Questions

# Write a program to take principal amount, rate of interest, and time from the user and calculate simple interest.
p  = int(input("enter the principle of ammount :="))
r =  int(input("enter the rate of interest :="))
t =  int(input("enter the time of year :="))
c = p * r * t / 100 
print(c)

# Write a program to take length and width from the user and calculate the area of a rectangle.
w = int(input("enter the width :="))
l = int(input("enter the lenth :="))
r = w * l
print(r)

# Write a program to take radius from the user and calculate the area of a circle.
PI = 3.14
radius = int(input("enter the radius :="))
r = 2 * PI * r
print(r)



# Write a program to take distance in kilometers and convert it into meters and centimeters.
kilometers = int(input("enter the kilometers :="))

meters = kilometers * 1000
centimeter = kilometers * 10000
print("meters is :=",meters)
print("centimeters is :=",centimeter)

# Write a program to take salary, bonus, and deduction from the user and calculate final salary.
salary = 100000
bonus = 2000
ded = salary - bonus 
print("deduction is :=",ded)

# Write a program to take product name, price, quantity, and discount amount, then calculate final bill.
name = input("enter the name :=")
price = int(input("enter the price :="))
quantity = int(input("enter the quantity :="))
discount = int(input("enter the dicount :="))

amount = price * quantity 

bill = amount * discount

print("discount is :=",discount)
print("amount is :=",amount)
print("bill is :=",bill)

# Write a program to take student name and marks of 5 subjects, then print total, average, and percentage.
name = input("enter the name :=")
sub1 = int(input("enter the sub1 :="))
sub2 = int(input("enter the sub2 :="))
sub3 = int(input("enter the sub3 :="))
sub4 = int(input("enter the sub4 :="))
sub5 = int(input("enter the sub5 :="))

total = sub1 + sub2 + sub3 + sub4 + sub5
ave = total // 5
print("total is :=",total)
print("ave is :=",ave)

# Write a program to take your first name and last name separately and print your full name.
first_name = input("enter the name :=")
last_name = input("enter the last name :=")

print(f"My full name is {first_name}{last_name}")

# Write a program to take a number from the user as input and print its value, type before conversion, value after conversion, and type after conversion.
number = int(input("enter the number :="))
print(type(number))
num1 = str(number)
print(num1)
print(type(num1))

# # Day 1 Mini Project

# Project: Student Profile Generator

# Create a Python program that takes student details from the user and prints a clean student profile.

# Your program should take:

# Student name
# Roll number
# College name
# Course name
# Semester
# Python marks
# Data Science marks
# Maths marks

name = input("enter the name :=")
roll_num = int(input("enter the roll number :="))
collage_name = input("enter the clg name :=")
course_name = input("enter the course name :=")
semester = int(input("enter the semester :="))

p_marks = int(input("enter the python marks :="))
d_science = int(input("enter the data science marks :="))
m_marks = int(input("enter the maths marks :="))

total = p_marks + d_science + m_marks 
print(total)

print("\n------ Student Profile ------")
print(f"Student Name       : {name}")
print(f"Roll Number        : {roll_num}")
print(f"College Name       : {collage_name}")
print(f"Course Name        : {course_name}")
print(f"Semester           : {semester}")
print(f"Python Marks       : {p_marks}")
print(f"Data Science Marks : {d_science}")
print(f"Maths Marks        : {m_marks}")
print(f"Total Marks        : {total}")
print("-----------------------------")

