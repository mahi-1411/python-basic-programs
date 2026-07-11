#single inheritance :=

# Easy Level

# Create an Animal class and a Dog class. The Dog class should inherit from Animal.
class animal():
    def fun1(self):
        print("hello")

class dog(animal):
    def fun2(self):
        print("how are you")

d = dog()
d.fun1()
d.fun2()

# Create a Vehicle class and a Car class. The Car class should inherit from Vehicle.
class vehical():
    def veh(self):
        print("car is nice")

class car(vehical):
    def c(self):
        print("and colour is also nice")

c = car()
c.veh()
c.c()

# Create a Person class and a Student class. The Student class should inherit from Person.
class person():
    def per(self):
        print("mahi is good person")

class student(person):
    def std(self):
        print("she is also good student")

s = student()
s.per()
s.std()

# Create a Shape class and a Rectangle class. The Rectangle class should inherit from Shape.
class shap():
    def rec1(self):
      name1 = int(input("enter the l:= "))
      name2 = int(input("enter the b:= "))
      rac = name1 * name2
      print(rac)

class rec(shap):
    def rec2(self):
        print("it shap is ractangle")

r = rec()
r.rec1()
r.rec2()

# Medium Level with constructor :=

# # Create a Book class with book details. Create a LibraryBook class that inherits from Book and displays availability.
class book():
    def __init__(self):
        print(" all books are avilable in library you need which book select book ")

class librarybook(book):
    def __init__(self):
        super().__init__()
        name = input("enter the book name :=")
        librarybook = ("horror , romantic , action , study")
        if name in librarybook:
            print("books are avilable")
        else:
            print("books are not avilable")

l = librarybook()

# Create a Mobile class with brand and model. Create a Smartphone class that inherits from Mobile and adds RAM and storage.
class mobile():
    def __init__(self):
        brand = input("enter the brand :=")
        model = input("enter the model :=")
        print("brand :=",brand)
        print("model :=",model)

class smartphone(mobile):
    def __init__(self):
        super().__init__()
        ram = int(input("enter the ram :="))
        storage = int(input("enter the storage :="))
        print("mobile ram =" , ram)
        print("mobile storage :=",storage)

m = smartphone()

# Create a User class. Create an Admin class that overrides a method.
class user():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("name is ",self.name)

class admin(user):
    def __init__(self,name,id):
        super().__init__(name)
        self.id = id

    def fun2(self):
        print("id is",self.id)

a = admin("mahi",121)
a.fun1()
a.fun2()    

# Create a Product class. Create an ElectronicProduct class that calculates warranty.
class product():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("brand name is ",self.name)

class ep(product):
    def __init__(self,name,price):
        super().__init__(name)
        self.price = price

    def fun2(self):
        print("product price is :=",self.price)

e = ep("ac",30000)
e.fun1()
e.fun2()

# Create a Movie class. Create a WebSeries class with seasons.
class movie():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("movie name is :=",self.name)

class webseries(movie):
    def __init__(self,name,sname):
        super().__init__(name)
        self.sname = sname

    def fun2(self):
        print("series name is :=",self.sname)

w = webseries("cocktail","allince")
w.fun1()
w.fun2()

# Create a School class. Create a Teacher class with subject.
class school():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("school name is :=",self.name)

class teacher(school):
    def __init__(self,name,tname):
        super().__init__(name)
        self.tname = tname

    def fun2(self):
        print("my teacher name is :=",self.tname)

t = teacher("tapovan","ronak sir")
t.fun1()
t.fun2()

# Create a Company class. Create an Intern class with stipend.
class company():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("company name is :=",self.name)

class internclass(company):
    def __init__(self,name,class1):
        super().__init__(name)
        self.class1 = class1

    def fun2(self):
        print("class1 number is :=",self.class1)
        
c = internclass("GOOGLE",1)
c.fun1()
c.fun2()


