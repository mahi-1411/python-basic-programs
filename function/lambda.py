#lambda

# 1)
# Create a list of 5 numbers and print it.
name = [1,4,3,2,5]
print(name[0])

# 2)
# Print the last element of a list.
name = [4,6,5,7,4]
print(name[-1])

# 3)
# Find the length of a list.
name = [3,5,4,6,7]
print(len(name))

# 4)
# Check whether a number exists in a list.
name = [3,4,5,2,6,4]

if 3 in name:
   print("yes")

else:
   print("no")

# 5)
# Add an element to the end of a list.
name = [2,3,4,5,6]
name.append(9)
print(name)

# 6)
# Insert an element at a specific position.
name = [4,4,6,3,2,1]
name.insert(3,100)
print(name)

# 7)
# Remove an element from a list.
name = [2,4,3,5,6]
name.remove(3)
print(name)

# 8)
# Print all elements of a list using a loop.
list = [3,5,4,6,7,8]
for i in list:
   print(i,end=" ")