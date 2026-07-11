
# Multiple Inheritance

# Create a Camera class and a Phone class. Create a Smartphone class that inherits from both.
class camera():
    def __init__(self):
        super().__init__()
        print("365")

class phone():
    def __init__(self):
        super().__init__()
        print("iphone")

class smartphone(camera , phone):
    def __init__(self):
        super().__init__()
        print("samsung")

s = smartphone()

# Create a Singer class and a Dancer class. Create a Performer class that inherits from both.
class singer():
    def fun1(self):
        print("arjit singh")

class dancer():
    def fun2(self):
        print("Michael Jackson")

class performer(singer , dancer):
    def fun3(self):
        print("both are world famous")

p = performer()
p.fun1()
p.fun2()
p.fun3()

# Create a Father class and a Mother class. Create a Child class that inherits from both.
class father():
    def fat(self):
        print("my father name is nileshbhai")

class mother():
    def mon(self):
        print("my mother name is alpaben")

class child(father , mother):
    def chi(self):
        print("both are good person")

c = child()
c.fat()
c.mon()
c.chi()

# Create a Writer class and a Teacher class. Create a Professor class that inherits from both.
class writer():
    def fun1(self):
        print("good writer")

class teacher():
    def fun2(self):
        print("my teacher name is ronak sir")

class professor(writer , teacher):
    def fun3(self):
        print("good")

p = professor()
p.fun1()
p.fun2()
p.fun3()

# Create a Printer class and a Scanner class. Create an AllInOnePrinter class that inherits from both.
class printer():
    def fun1(self):
        print("zcard")

class scanner():
    def fun2(self):
        print("bvhsth")

class allprinter(printer ,scanner):
    def fun3(self):
        print("both are good")

a = allprinter()
a.fun1()
a.fun2()
a.fun3()

# Multiple Inheritance Constructor

# Create a Father class and a Mother class. Create a Child class that inherits from both. Use constructors to initialize all details.
class father():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("my father name is :=",self.name)

class mother():
    def __init__(self,cook):
        self.cook = cook

    def fun2(self):
        print("best cook name is :=",self.cook)

class child(father , mother):
    def __init__(self,name,cook,name1):
        father.__init__(self,name)
        mother.__init__(self,cook)
        self.name1 = name1

    def fun3(self):
        print("both child name is :=",self.name1)

name = input("enter the father name :=")
cook = input("enter the best mother shafe name :=")
name1 = input("enter the child name :=")

c = child(name,cook,name1)
c.fun1()
c.fun2()
c.fun3()


# Create a Mobile class and a Camera class. Create a Smartphone class that inherits from both. Use constructors to store all information.
class mobile():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("mobile name is :=",self.name)

class camera():
    def __init__(self,ram):
        self.ram = ram

    def fun2(self):
        print("camero store is :=",self.ram)

class smartphone(mobile , camera ):
    def __init__(self,name,ram,smartphone):
        mobile.__init__(self, name)
        camera.__init__(self, ram)
        self.smartphone = smartphone

    def fun3(self):
       print("smartphone name is :=",self.smartphone)

s = smartphone("iphone", "x5", "vivo")
s.fun1()
s.fun2()
s.fun3()

# Create a Teacher class and a Singer class. Create a MusicTeacher class that inherits from both using constructors.
class teacher():
    def __init__(self,name):
        self.name = name

    def fun1(self):
        print("teacher name is :=",self.name)

class singer():
    def __init__(self,voice):
        self.voice = voice

    def fun2(self):
        print("voice is :=",self.voice)

class musicteacher(teacher,singer):
    def __init__(self,name,voice,name1):
        teacher.__init__(self, name)
        singer.__init__(self , voice)
        self.name1 = name1
    def fun3(self):
        print("best music teacher name is :=",self.name1)

name = input("enter the singer name :=")
voice = input("enter the singer voice :=")
name1 = input("enter the music teacher name :=")

m = musicteacher(name,voice,name1)
m.fun1()
m.fun2()
m.fun3()

class pizza():
    def __init__(self,name,price):
        self.name = name
        self.price = price

    def fun1(self):
        print("pizza name is :=",self.name)
        print("pizza price is :=",self.price)

class pasta():
    def __init__(self,name1):
        self.name = name1

    def fun2(self):
        print("pasta name is :=",self.name)

class dosa(pizza , pasta):
    def __init__(self,name,price,name1,type):
        pizza.__init__(self,name,price)
        pasta.__init__(self,name1)
        self.type = type

    def fun3(self):
        print("dosa type is :=",self.type)

d = dosa("margrita",750,"white sos","palakpanir")
d.fun1()
d.fun2()
d.fun3()
