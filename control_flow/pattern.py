# 1. Right Triangle ⭐

# # # Output:

# #  *
# #  **
# #  ***
# #  ****
# #  *****

n = int(input("enter the number:-"))
for i in range(1,n+1):
    for j in range(1,i+1):
     print("*",end="")
    print("")

# # # 2. Reverse Triangle ⭐

# # # Output:

# # # *****
# # # ****
# # # ***
# # # **
# # # *

n = int(input("enter the number :-"))

for i in range(1,n+1):

    for j in range(0,(n-i)+1):
     
     print("*",end="")

    print("")

# # # 3. Number Triangle 🔢

# # # Output:

# # # 1
# # # 12
# # # 123
# # # 1234
# # # 12345


n = int(input("enter the number :-"))
for i in range(1,n+1):
   
   for j in range(1,i+1):

    print(j,end="")

   print("")

#  4. Same Number Pattern 🔢

# # # Output:

# # # 1
# # # 22
# # # 333
# # # 4444
# # # 55555

n = int(input("enter the number :-"))

for i in range(1,n+1):
   
   for j in range(1,i+1):

    print(i,end="")

   print("")


 # 5. Square Pattern ⭐

# # # Output:

# # # *****
# # # *****
# # # *****
# # # *****
# # # *****

n = int(input("enter the number :-"))

for i in range(1,n+1):
   
   for j in range(1,n+1):

    print("*",end="")

   print("")

# # # 6. Number Square 🔢

# # # Output:

# # # 12345
# # # 12345
# # # 12345
# # # 12345
# # # 12345

n = int(input("enter the number :-"))

for i in range(1,n+1):
   
   for j in range(1,n+1):

    print(j,end=" ")

   print("")

# # # 7. Alphabet Pattern 🔤

# # # Output:

# # # A
# # # AB
# # # ABC
# # # ABCD
# # # ABCDE

a = int(input("enter the number :-"))

for i in range(1,a+1):
  
  for j in range(65,65+i):

    print(chr(j),end="")

  print("")


# # # 8. Reverse Number Triangle 🔢

# # # Output:

# # # 12345 
# # # 1234
# # # 123
# # # 12
# # # 1

n = int(input("enter the number :-"))

for i in range(0,n+1):
  
  for j in range(1,(n-i)+1):

    print(j,end="")

  print("")
   
# # # 9. Floyd's Triangle 🔥

# # # Output:

# # # 1
# # 2 3
# # 4 5 6
# # 7 8 9 10
# # 11 12 13 14 15

n = int(input("enter the number :-"))

num = 1

for i in range(1,n+1):
  
  for j in range(1,i+1):

    print(num,end=" ")

    num+=1

  print("")

# A
# B C
# D E F
# # G H I J

n = int(input("enter the number :-"))

c = 65

for i in range(1,n+1):

    for j in range(1,i+1):
     
     print(chr(c),end="")

     c = c+1

    print("")

# # 10. Pyramid ⭐chr()

# # Output:

# #     *
# #    ***
# #   *****
# #  *******
# # *********

n = int(input("enter the number :-"))

for i in range(1,n+1):

    for j in range(1,(n-i)+1):
     
     print(" ",end="")

    for k in range(1,i+1):
     
     print("*",end="")

    for l in range(2,i+1):
     
     print("*",end="")

    print("")

# 11)

# n = int(input("enter the number:-"))
#  *******
#   *****
#    ***
#     *

for m in range(1,n+1):

    for o in range(1,m+1):

        print(" ",end="")

    for p in range(1,(n-m)+1):
     
     print("*",end="")

    for a in range(2,(n-m)+1):
     
     print("*",end="")

    print("")


# # 12. Diamond ⭐

# # Output:

# #     *
# #    ***
# #   *****
# #  *******
# # *********
# #  *******
# #   *****
# #    ***
# #     *

rows = 5

# Upper part
for i in range(1, rows + 1):

    for space in range(rows - i):
        print(" ", end="")

    for star in range(2 * i - 1):
        print("*", end="")

    print()


# Lower part
for i in range(rows - 1, 0, -1):

    for space in range(rows - i):
        print(" ", end="")

    for star in range(2 * i - 1):
        print("*", end="")

    print()

# # 13. Character Square 🔤

# Output:

# ABC
# ABC
# #ABC

n = int(input("enter the number :-"))

for i in range(1,n+1):
  
  for j in "ABC":

    print(j,end="")

  print("")

# 14. Character Triangle 🔤
# Output:

# A
# AB
# ABC
# ABCD
# ABCDE

n = int(input("enter the number :-"))

c = 65

for i in range(1,n+1):

  for j in range(65,65+i):
   
   print(chr(j),end="")

   c = c+1

  print("")

# 15. Continuous Numbers 🔢

# # Output:

# # 1
# # 23
# # 456
# # 78910  

n = int(input("enter the number :-"))

count = 1

for i in range(1,n+1):

    for j in range(1,i+1):
      
      print(count,end=" ")

      count+=1

    print("")

# 16)
# #     1
# #    12  1
# #   123  21
# #  1234  321
# # 12345  4321

n = int(input("enter the number:-"))

for i in range(1,n+1):

    for j in range(1,(n-i)+1):
     
     print(" ",end="")
    
    for k in range(1,i+1):
      
      print(k,end="")

    for j in range(i-1, 0, -1):
     
     print(j, end="")

    print("")
 
# 17)

# # 1
# # 333
# # 55555
# # 7777777

n = int(input("enter the number :-"))

for i in range(1,n+1):

  for j in range(1,(n-i)+1):

    print("-",end="")

  print("")

