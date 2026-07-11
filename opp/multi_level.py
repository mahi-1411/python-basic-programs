# Multilevel Inheritance

# Create a Grandparent class, a Parent class that inherits from it, and a Child class that inherits from Parent.
class grandfather():
    def __init__(self):
        print("hello good morning")

class parent(grandfather):
    def __init__(self):
        super().__init__()

        print("how are you")
class child(parent):
    def __init__(self):
        super().__init__()
        print("you are good")

c = child()

# Create a LivingThing class, an Animal class that inherits from it, and a Dog class that inherits from Animal.
class livingthing():
    def fun1(self):
        print("good")

class animal(livingthing):
    def fun2(self):
        print("how are you")

class dog(animal):
    def fun3(self):
        print("fine")

d = dog()

d.fun1()

d.fun2()

d.fun3()

# Create a Vehicle class, a Car class that inherits from it, and an ElectricCar class that inherits from Car.
class vehicle():
    def __init__(self):
        print("car")
        
class car(vehicle):
    def __init__(self):
        super().__init__()
        print("it is rolls royals")

class electriccar(car):
    def __init__(self):
        super().__init__()
        print("its colour is black")

c = car()

e = electriccar()

# Create a Person class, a Teacher class that inherits from it, and a MathTeacher class that inherits from Teacher.
class person():
    def fun1(self):
        print("hello")

class teacher(person):
    def fun2(self):
        print("how are you")

class mathteacher(teacher):
    def fun3(self):
        print("it is good")

m = mathteacher()
m.fun1()

m.fun2()

m.fun3()

# Create a Computer class, a Laptop class that inherits from it, and a GamingLaptop class that inherits from Laptop.
class computer():
    def __init__(self):
        print("hp")

class laptop(computer):
    def __init__(self):
        super().__init__()
        print("dell")

class gaminglaptop(laptop):
    def __init__(self):
        super().__init__()
        print("lenovo")

g = gaminglaptop()

l = laptop()

#  Create a multilevel inheritance structure:

# Question 1: Person → Employee → Manager

class person():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("person name is :=",self.name)

class employe(person):
    def __init__(self,name,number):
        super().__init__(name)
        self.number = number

    def fun2(self):
        print("enter the person number :=",self.number)

class manager(employe):
    def __init__(self,name,number,id):
        super().__init__(name,number)
        self.id = id

    def fun3(self):
        print("enter the manager id:=",self.id)

m = manager("mahi","6355928567",132)
m.fun1()
m.fun2()
m.fun3()

# Question 2: Vehicle → Car → ElectricCar
class vehicle():
    def __init__(self,brand):
        self.brand = brand

    def start(self):
        print("brand name is :=",self.brand)

class car(vehicle):
    def __init__(self,brand,model):
        super().__init__(brand)
        self.model = model

    def drive(self):
        print("model is :=",self.model)

class electriccar(car):
    def __init__(self,brand,model,battery):
        super().__init__(brand,model)
        self.battery = battery

    def charge(self):
        print("electric car battery is :=",self.battery)

e = electriccar("KIA","x5",50000)
e.start()
e.drive()
e.charge()

# Question 3: Animal → Mammal → Dog
class animal():
    def __init__(self,name):
        self.name = name

    def eat1(self):
        print("animal name is :=",self.name)

class mammal(animal):
    def __init__(self,name,eat):
        super().__init__(name)
        self.eat= eat

    def walk(self):
        print("animal walk is :=",self.eat)

class dog(mammal):
    def __init__(self , name ,eat ,speak):
        super().__init__(name,eat)
        self.speak = speak

    def bark(self):
        print("dog speak is :=",self.speak)

d = dog("dog","lightly","bhow")
d.eat1()
d.walk()
d.bark()

