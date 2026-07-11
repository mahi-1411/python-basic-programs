# 1)
def hello():
    print("hello")
hello()

# 2)
def animal(name):
    print("hello",name)
animal("lion")

# 3)
def add(a,b):
    print("sum =",a+b )
add(10,20)

# 4)
# Create a function to print "Hello World".
def hello():
   print("hello world")
hello()

# 5)
# Create a function that takes a name and prints a welcome message.
def welcome(name):
   print("welcome",name)
welcome("name")

# 6)
# Create a function to check whether a number is even or odd.
def number(number):

    if number % 2 == 0:
        return "even"
    
    else:
      return "odd"
print(number(7))

# 8)
# Create a function to find the square of a number.

def squere(number):
    return number * number 
print(squere(5))

# 9)
# Create a function to find the cube of a number.
def cube(number):
    return number * number * number
print(cube(3))

# 10)
# Create a function to find the maximum of two numbers.
def number(a , b):
    if a > b:
        return "a is big"
    
    else:
        return "b is big"
print(number(10,20))

# 11)
# Create a function to find the minimum of two numbers.
def number(a , b):
    if a > b:
        print ("a is big")

    else:
        print ("b is big")
number(10,20)

# 12)
# Create a function to calculate the area of a rectangle.
def area(l,w):
    return l * w
print(area(10,5))

# 13)
# Create a function to calculate the circumference of a circle.
def circle (r):
    return 2 * 3.14 * r
print(circle(2))


# Medium Level

# 14)
# Create a function to check whether a number is prime.
def prime(number):
 
 for i in range(2,number+1):
        
        if number % i == 0:
            return "prime"
        
        else:
            return "not prime"
print(prime(6))

# 15)
# Create a function to find the factorial of a number.

def fact(number):
    cnt = 1

    for i in range(1, number + 1):
        cnt = cnt * i
    return cnt

out = fact(5)
print(out)

# 16)
# Create a function to reverse a string.

def rev(name):
 rev = "" 

 for i in name:
     
     rev = i + rev
 return rev

print(rev("mahi"))

# 17)
# Create a function to count vowels in a string.

def vowel(name):
 count = 0

 for i in name:
   
   if i in "aeiou":
       count+=1

 return count

print(vowel("mahi jasani"))   

# 18)
# Create a function to check whether a string is a palindrome.
def pal(number):
 
 number = str(number)
 pal = ""

 for i in number:
    pal = i + pal

 if pal == number:
    return "pal"
 
 else:
    return "not pal"
print(pal(153))

# 19)
# Create a function to find the largest number in a list.
def large (lst):
   
   large = lst[0]

   for i in lst:
      
      if i < large:
         large = i

   return large

number = [10,20,30,56,80]
print(large(number))
   
# 20)
# Create a function to calculate the average of list elements.

def ave(num):
   total = sum(num)
   ave = total // len(num)
   return ave

print(ave([10,20,56,40,70]))

# 21)
# Create a function to count even and odd numbers in a list.

def num(number):

   even_num = 0
   odd_num = 0

   for i in number:
      
      if i % 2 == 0:
        even_num+=1
 
      else:
         odd_num+=1

   return odd_num , even_num

print(num([1,2,4,5,3]))

# 22)
# Create a function to find the sum of digits of a number.

def sum(number):
 sum = 0

 for i in str(number):
    sum = sum + 1
    return sum

print(sum([1234534]))

# hard level:-

# 23)
# Create a function to generate the Fibonacci series up to N terms.

def fib(number):
 a = 0
 b = 1

 for i in range(number):
    print(a)
    c = a + b
    a = b
    b = c

fib(5)

# 24)
# Create a function to check whether a number is an Armstrong number.
def arm(number):
   
   n = 0

   s = str(number)

   for i in s:
      ar = int(i) ** len(s)
      n = ar + n

   if n == number:
      print("armstrong")

   else:
      print("not armstrong")

arm(153)

# 25)
# Create a function to find the second largest element in a list.

def lar(number):
   number = sorted(number)
   return number[-2]

print(lar([1,4,3,5,6,10,9]))

# 26)
# Create a function to remove duplicate elements from a list.
def dup(number):
   return list(set(number))

print(dup([1,3,4,5,5,4,6]))

# 27)
# Create a function to count the frequency of each character in a string.
def char(name):
   
   for i in name:

    print (i,"=", name.count(i))

char("maahi") 

# 28)
# Create a function to merge two lists without duplicates.
def mer(number,fruit):
   number.extend(fruit)
   print(number)

mer([1,2,3,4,3,5] ,["banana","chiku"])

