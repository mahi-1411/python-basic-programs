# 1)
try:
    a = int(input("enter the number a :="))
    b = int(input("enter the number b :="))
    num = (a / b)
    print(num)

except ZeroDivisionError:
    print("can not be divided zero")

else:
    print("divisable")

# 2)
try:
    number = int(input("enter the number :="))
    number1 = int(input("enter the number1 :="))
    num3 = (number//number1)
    print(num3)

except ZeroDivisionError:
    print("can not be deivisable by zero")

except ValueError:
    print("plz only number ")


finally:
    print("completed")

# 3)
try:
    number = [10,20,30]

    if number[0] == 10:
        print("this is right")
    
except:
    print("not avilable")

else:
    print("correct")

# 4)
try:
    n = {
        "name" : "mahi",
        "age " : 19 
    }

    key = input("enter the key :=")

    print(n[key])

except KeyError:
    print("key not found")

else:
    print("this is right")

finally:
    print("completed")

# 5)
try:
    age = int(input("enter the age :="))

    if age < 18:
       raise ValueError("you are not aligable")

except :
    print("age is not greater than 18")

else:
    print("aligable")

# 6)
try:
    salary = int(input("enter the salary :="))
    
    if salary <= 0:
        raise ValueError("enter the possitive number")

    if salary > 0:
        print("salary",salary)

except ValueError as e:
    print(e)


finally:
    print("completed")

# 7)
try:
    temp = int(input("enter the temp :="))

    if temp < -50 or temp > 60:
     raise ValueError("this is not avilable")
    
except ValueError as e:
   print(e)
   

else:
   print("completed")


# 8)
class PassError(Exception):
    pass
try:
    password = input("enter the pass :=")

    if len(password) < 8:
        raise PassError(" enter minimun number of 8")
    
except PassError as e:
    print(e)

else:
    print("password is correct")

finally:
    print("login successfull")







    

