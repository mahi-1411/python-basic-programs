a = 40

if a > 60 :
    print("a is big")

else :
    print("b is big")

# 2)
a = int (input ("enter the money :-"))

if a == 40:
    print("i have a book")

elif a == 60 :
    print("i have a purchase a pen ")

else :
    print("i have a purchase colour  ")

# 3)
a = int(input("enter the number  A :-"))
b = int(input("enter the number  B :-"))

if a > b :
    print(" a is greater than")
elif b > a:
    print("b is greater")
else :
    print("both are equal")

# 4)
gend = input("enter the gender (M ya F ) :-")

if gend == 'M' or gend == 'm':
    print("good morning sir")
elif gend == 'F' or gend == 'f':
    print("good morning mem")
else:
    print("unidentified gender ")

# 5)
a = int(input("plz tell me number :-"))

if a % 2 == 0:
    print("this is even number ")
else:
    print("this is odd  number ")

# 6)
name = input("enter the name :-")
age = int(input("enter the age :-"))

if age >=18:
    print(f"{name} you are eligable for vote ")
else:
    print(f"{name} you are not aligable for vote")
    print("after", 18 - age,"year you can vote " )

# 7)
year = int(input("enter the year :-"))

if year % 100 == 0 and year % 400==0:
    print("this is a leap year")
elif year % 100 != 0 and year % 4 ==0:
    print("this is leap year ")
else:
    print("this is normal year ")

# 8)
temp = int(input("enter the temp :-"))

if temp < 0:
    print("freezing cold") 
elif temp > 0 and temp < 10:
    print("very cold")
elif temp >= 10 and temp < 20:
    print("cold")
elif temp >= 20 and temp < 30:
    print("pleasant")
elif temp >= 30 and temp < 40:
    print("hot")
else:
    print("very hot")

#  9)
a =input("enter the number :-").lower()
if a == "a" or a == "e" or a=="i" or a=="o" or a=="u":
    print("this is vowels")
else:
    print("consonant")

# 10)
a = int(input("enter the number"))
b = int(input("enter the number"))
# ope = '+','-','*','/'
choice = input("enter the ope :- ")

if choice =='+':
    print(" ans " ,a+b)
elif choice =='*':
    print("ans" ,a*b)
elif choice =='/':
    print("ans" ,a/b)
elif choice =='-':
    print("ans" ,a-b)
else:
    print("this is not count")

# 11)
marks = int(input("enter the marks  :-"))

if marks > 35:
    print( "this is pass ")
    print("grade A")
else : 
    print(" this is fail")
    print("grade B")

# 12)
amount = float(input("enter the product ammount :-"))

if amount >= 5000 :
     discount =amount * 0.20
elif amount <= 2000: 
    discount =amount * 0.10
elif amount <= 1000:
     discount =amount * 0.5
else:
     print("no discount")
total_amount = amount - discount

print(" purchase amount = ", amount)
print(" purchase discount", discount)
print("total_amount =" , total_amount  )

# 14)
user = int(input("enter the electricity bill"))

if user > 50:
    bill  = user * 15
elif user < 50:
    bill = user * 10 
else:
    bill = 0
print("bill",bill)

# 15)
age = int(input("enter the age :-"))

if age < 19:
    print("catagory is child")
elif age >= 19 and age < 35:
    print("catagory is tenager")
elif age >=35 and age < 60:
    print("this is adult")
else:
    print ("senior citizion")

# 16)
amount = int(input("enter the amount"))

if amount < 500:
    print("does not widraw") 
else:
    print("you can widraw")

# 17)
sub1 = int(input("enter the marks :-"))
sub2 = int(input("enter the marks :-"))
sub3 = int(input("enter the marks :-"))
total = sub1+sub2+sub3
percentage = (total * 100 / 300 )

if sub1 >= 35 and sub2 >=35 and sub3 >=35 and percentage >= 40:
    print("the student is pass")
else:
    print("student is fail")

# 18)
username = str(input("enter the username:-"))
password = int(input("enter the password :-"))

if username == "mahi" and password == 1234:
    print("login successfull")
else:
    print("login not successfull")

# 19)
amount = int(input("enter the amount :-"))
didcustion= int(input("enter the diduction"))

text = amount - didcustion 
if amount >= 40000 and amount < 60000:
        income =text * 0.05
else:
        income=text*0.10
total = income + text
print("amount=",amount)
print("didcustion=",didcustion)  
print("income=",income)  
print("total",total)

# 20)
a = int(input("enter the number a :-"))
b = int(input("enter the number b :-"))
c= int(input("enter the number c:-"))
d = int(input("enter the number d :-"))
e = int(input("enter the number e :-"))

if a > b and a > c and a > d and a > e :
    print("a is  greater number ")
elif b > a and b > c and b > d and b > e:
    print("b is  greater")
elif c > a and d > c and c > e and c < b:
    print("c is  greater")
elif d > a and d > c and d > b and d > e:
    print("d is  greater")
elif e > a and e > c and e > d and e > c:
    print("e is  greater")

# 21)  
a = int(input("enter the number a :-"))
b = int(input("enter the number B :-"))
if a < b: 
    print("a is negative")
elif a > b:
    print("a is possitive")
else:
    print("zero")

# 22)
age = int(input("enter the age :-"))
salary = int (input("enter the salary :-"))
if age >=18 and age < 70 and  salary >= 20000 and salary < 100000:
    print ("give the loan")
else:
    print("not give the loan")
 
# 23)
age = int(input("enter the age :-"))
if age >= 18:
    print("aligable for vote ")
else :
    print("not aligable for vote")

# 24)
income =int(input("enter the income :-"))
age = int(input("enter the age :-"))

if age >= 18 and income >=100000:
    print("give the scholarship")
elif age < 18 and income < 100000:
    print("not give the scholarship")
else:
    print("   ")

# 25)
income = float(input("enter the income"))

if income  < 500000 :
    tax = income * 0.0
else:
    tax = income * 0.18
print("tax=" ,tax)

total = income - tax
print("total" , total)

# 26)
sub1 = int(input("enter the marks 1:-"))
sub2 = int(input("enter the marks 2 :-"))
sub3 = int(input("enter the marks  3 :-"))
sub4 = int(input("enter the marks  4 :-"))
sub5 = int(input("enter the marks  5 :-"))
total = sub1 + sub2 + sub3 + sub4 + sub5
print("total",total)
per = (total * 100) / 500
print("per",per)

# 27)
attand = int(input("enter the attand :-"))

if per > 95 :
    print("give the scholarship")
else:
  if attand > 75 and attand < 100:
    print("give the scholarship")
  else:
    print("not give the scholarship")

# 28)
# email/ pass
email = "mahi jasani"
password = 1234

uemail = input("enter the uemail :-")
upassword = int(input("enter the pass :-"))


if uemail == email:
    print("login successfull")
    if upassword == password:
       print("succesfull")
    else:
        print("password is wrong")
else:
    print(" not succesfull")

# 29)
# greater number :

a = int(input("enter the a :-"))
b = int(input("enter the b :-"))
c = int(input("enter the c :-"))
d = int(input("enter the d :-"))
e = int(input("enter the e :-"))

if a > b:
    if a > c:
        if a > d:
            if a > e:
                print("a is big")
            else:
                print("e is big")
        else:
            if d > e:
                print("d is big")
            else:
                print("e is big")
    else:
        if c > d:
            print("c is big")
        else:
            print("d is big")
            if d > e:
                print("d is big")
            else:
                print("e is big")
else:
    if b > c:
        if b > d:
            if b > e:
                print("b is big")
            else:
                print("e is big")  
        else:
            if d > e:
                print("d is big")
            else:
                print("e is big")
    else:
        if c > d:
            print("c is big")
        else:
            print("d is big")
            if c < e:
                print("c is big")
            else:
                print("e is big")

# 30)
#nested if else :
age = int(input("enter the age  :-"))
income = int(input("enter the income :-"))
marks = int(input("enter the marks :-"))

if age >= 18 :
    if income  < 100000:
        if marks >= 80:
            print("eligable for scholarship")
        else :
            print("not eligable for marks")
    else:
        print("not eligable for income")
else:
    print("not aligable for age ") 

# 31)
yearofe = int(input("enter the year of exper")) 
rating = int(input("enter the rating :-"))
if yearofe >= 5:
    if rating >= 4:
        print("give the bonus")
    else: 
        print("not give bonus becuse rating is not less then")
else:
    print("not give the bonus becus yearofe  is not less then ")

