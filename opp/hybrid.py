# Hybrid Inheritance

# # Create class A. Create classes B and C that inherit from A. Create class D that inherits from both B and C.
class A():
    def __init__(self):
        print("hello")

class B(A):
    def __init__(self):
        super().__init__()
        print("how are you")

class c(A):
     def __init__(self):
         super().__init__()
         print("i am fine")

class d (B , c):
    def __init__(self):
        super().__init__()
        print("good")

d1 = d()
d2 = B()
d3 = c()


# # Create a Person class. Create Father and Mother classes that inherit from Person. Create a Child class that inherits from both.
class person():
    def __init__(self ,name):
        self.name = name 
    
    def fun1(self):
        print("person name is :=",self.name)

class father(person):
    def __init__(self,name,behaviour):
        person.__init__(self,name)
        self.behaviour = behaviour

    def fun2(self):
        print("father behave is :=",self.behaviour)

class mother(person):
    def __init__(self,name,walk):
        person.__init__(self,name)
        self.walk = walk

    def fun3(self):
        print("mother walk is :=",self.walk)

class child(father,mother):
    def __init__(self,name,behaviour ,walk,voice):
        father.__init__(self,name,behaviour)
        mother.__init__(self , name ,walk)
        self.voice= voice
    
    def fun4(self):
        print("child voice is :=",self.voice)

name = input("enter the person name is :=")
behaviour = input("enter the behave :=")
walk = input("enter the mother walk is :=")
voice = input("enter the child voice is :=")

c = child(name, behaviour, walk, voice)
c.fun1()
c.fun2()
c.fun3()
c.fun4()

# Create a Vehicle class. Create Car and Bike classes that inherit from Vehicle. Create a SportsVehicle class that inherits from both.
class vehicle():
    def fun1(self):
        print("name is :=")

class car(vehicle):
    def fun2(self):
        print("car name is :=")

class bike(vehicle):
    def fun3(self):
        print("bike name is :=")

class spotsvehicle(car , bike):
    def fun4(self):
        print("sportscar name is :=")

c = spotsvehicle()
c.fun1("car")
c.fun2("bmw")
c.fun3("honda")
c.fun4("spots")


class vehicle():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("vehicle is :=",self.name)

class car(vehicle):
    def __init__(self,name,colour):
        vehicle.__init__(self,name)
        self.colour = colour

    def fun2(self):
        print("car colour is :=",self.colour)

class bike(vehicle):
    def __init__(self,name,key):
        vehicle.__init__(self,name)
        self.key = key

    def fun3(self):
      print("bike key is :=",self.key)

class ecar(car,bike):
    def __init__(self,name,colour,key,battery):
        car.__init__(self,name,colour)
        bike.__init__(self,name,key)
        self.battery = battery

    def fun4(self):
        print("ecar battery is :=",self.battery)

e = ecar("kia","black","yes",2567)
e.fun1()
e.fun2()
e.fun3()
e.fun4()
    

