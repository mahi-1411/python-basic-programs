# # Hierarchical Inheritance

# # Create an Animal class. Create Dog and Cat classes that inherit from Animal.
class animal():
    def fun1(self):
        print("animal is good")

class dog(animal):
    def fun2(self):
        print("lion")

class cat(animal):
    def fun3(self):
        print("cat is called meouw")

c = cat()
c.fun1()
c.fun3()

d = dog()
d.fun1()
d.fun2()

# # Create a Shape class. Create Circle and Rectangle classes that inherit from Shape.
class shape():
    def __init__(self):
        print("round")  

class circle(shape):
    def __init__(self):
        super().__init__()
        print("2r")

class rect(shape):
    def __init__(self):
        super().__init__()
        print("lb")

c = circle()
r = rect()

# # Create a Person class. Create Student and Employee classes that inherit from Person.
class person():
    def fun1(self):
        print("this is good person")

class student(person):
    def fun2(person):
        print("he is intelligence student ")

class employe(person):
    def fun3(self):
        print("i have a good employes team")

s = student()
s.fun1()
s.fun2()

e = employe()
e.fun1()
e.fun3()

# # Create a Vehicle class. Create Bike and Bus classes that inherit from Vehicle.
class vehicle():
    def __init__(self):
        print("car")

class bike(vehicle):
    def __init__(self):
        super().__init__()
        print("honda")

class bus(vehicle):
    def __init__(self):
        super().__init__()
        print("ST")

b = bus()
b1 = bike()

# # herachical :=
         
# Question 1: Employee Management System:=
class employe():
    def __init__(self,name,salary):
        self.name = name 
        self.salary = salary

    def show_employe(self):
        print("employ name is :=",self.name)
        print("emplye slaray is :=",self.salary)

class manager(employe):
    def __init__(self,name,salary,department):
        super().__init__(name,salary)
        self.department = department

    def show_manager(self):
        print("department number is :=",self.department)

class devloper(employe):
    def __init__(self,name,salary,programing_language):
        super().__init__(name,salary)
        self.programing_language = programing_language

    def show_developer(self):
        print("programing langauge is :=",self.programing_language)

m = manager("mahi",500000,"id1")
m.show_manager()
m.show_employe()        

d = devloper("mahi",500000,"python")
d.show_developer()
d.show_employe()

# Question 2: Bank Account System
class bankaccount():
    def __init__(self,account_holderbalance):
        self.account_holderbalance = account_holderbalance

    def show_account(self):
        print(" balance is :=",self.account_holderbalance)

class savingaccount(bankaccount):
    def __init__(self,account_holderbalance,interest_rate):
        super().__init__(account_holderbalance)
        self.interest_rate = interest_rate

    def account(self):
        print(" intrest rate is :=",self.interest_rate)

class current_account1(bankaccount):
    def __init__(self,account_holderbalance,withdraw_limit):
        super().__init__(account_holderbalance)
        self.withdraw_limit = withdraw_limit
        
    def limit(self):
        print(" withdraw limit is :=",self.withdraw_limit)

account_holderbalance = int(input("enter the holder balance:="))
interest_rate = input("enter the intrest rate :=")

s = savingaccount(account_holderbalance,interest_rate)
s.show_account()
s.account()

account_holderbalance = int(input("enter the holder balance:="))
withdraw_limit = int(input("enter the withdraw limit :="))

c = current_account1(account_holderbalance,withdraw_limit)
c.show_account()
c.limit()

# Question 4 (Data Science Related)

# # Create a parent class DataScientist
class datascientist():
    def __init__(self,name,experience):
        self.name = name 
        self.experience = experience

    def fun1(self):
        print("name is :",self.name)

class ML_enginer(datascientist):
    def __init__(self,name,experience,model):
        super().__init__(name,experience)
        self.model = model

    def fun2(self):
        print("model is :=",self.model)

class Data_Analyst(datascientist):
    def __init__(self,name,exprience,tool):
        super().__init__(name,exprience)
        self.tool = tool

    def fun3(self):
        print("tool is :=",self.tool)


name = input("enter the name :=")
exeprience = int(input("enter the experience :="))
model = input("enter the model :=")

M = ML_enginer(name,exeprience,model)
M.fun1()
M.fun2()

name = input("enter the name :=")
exeprience = int(input("enter the experience :="))
tool = input("enter the tool :=")

d = Data_Analyst(name,exeprience,tool)
d.fun1()
d.fun3()