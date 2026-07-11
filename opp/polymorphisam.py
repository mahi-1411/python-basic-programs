# Create a Shape class with an area() method. Create Circle and Rectangle classes that calculate area differently.
class shape():
    def area(self,name):
        print("shape name is :=",name)

class circle(shape):
    def area1(self,shap):
        print("shape is :=",shap)

class ract(shape):
    def area2(self,height):
        print("rect height is :=",height)

c = circle()
r = ract()

c.area1("circle")
r.area2(151)

# Create a Dog class and a Cat class. Both should have a sound() method.
class dog():
    def sound(self):
        print("dog is bhow")

class cat():
    def sound(self):
        print("cat is meow")

d = dog()
c = cat()

d.sound()
c.sound()

# Create a Car class and a Bike class. Both should have a start() method.
class car():
    def start(self):
        print("car colour is black")

class bike():
    def start(self):
        print("bike is hero honda")

c = car()
b = bike()

c.start()
b.start()

# hard level

# Create a Hospital class with a treat_patient() method. Create Doctor, Nurse, and Physiotherapist classes that override treat_patient().
class hospital():
    def __init__(self,name,id):
        self.name = name 
        self.id = id

    def treat(self):
        print(self.name," hospital")
        print(self.id ,"hospital id ")

class doctor(hospital):
    def __init__(self,name,id):
        super().__init__(name,id)

    def treat(self):
        print(self.name ,"doctor")
        print(self.id ,"doctor id ")

class nurse(hospital):
    def __init__(self,name,id):
        super().__init__(name,id)

    def treat(self):
        print(self.name ,"nurse")
        print(self.id ,"nurse id ")

class Physiotherapist(hospital):
    def __init__(self,name,id):
        super().__init__(name,id)

    def treat(self):
        print(self.name ," Physiotherapist")
        print(self.id ,"Physiotherapist id ")

d = doctor("jeni","m1234")
n = nurse("jensi","y5436")
p = Physiotherapist("mahi","u6574")

for hospital in (d , n ,p):
    hospital.treat()


# Create a Delivery class with a deliver() method. Create BikeDelivery, DroneDelivery, and TruckDelivery classes that override deliver().
class delivery():
    def __init__(self,name,address):
        self.name = name
        self.address = address 

    def delive(self):
        print("delivery name is :",self.name)
        print("diliver address is :=",self.address)

class bike(delivery):
    def __init__(self,name,address):
         self.name = name
         self.address = address 

    def delive(self):
        print("bike name is :",self.name)
        print("bike address is :=",self.address)

class drond(delivery):
    def __init__(self,name,address):
         self.name = name
         self.address = address 

    def delive(self):
        print("drond name is :",self.name)
        print("drone address is :=",self.address)

class truck(delivery):
    def __init__(self,name,address):
         self.name = name
         self.address = address 

    def delive(self):
        print("truck name is :",self.name)
        print("truck address is :=",self.address)

b = bike("honda","canada")
d = drond("panda","japan")
t = truck("tata","mumbai")

for delivery in (b , d ,t):
    delivery.delive()

# Create a Game class with a play() method. Create Cricket, Football, and Chess classes that override play().
class game():
    def __init__(self,name):
        self.name = name

    def play(self):
        print("game name is :=",self.name)

class cricket(game):
    def __init__(self,name):
        self.name = name

    def play(self):
        print("cricket name is :=",self.name)


class football(game):
    def __init__(self,name):
        self.name = name

    def play(self):
        print("footballer name is :=",self.name)


class chess(game):
    def __init__(self,name):
        self.name = name

    def play(self):
        print("chessplayer name is :=",self.name)

c = cricket("virat")
f = football("ronaldo")
c1 = chess("gukes")


