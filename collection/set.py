# Create a set with 5 numbers and print it.
a = {1 , 3 ,4 ,2 , 5 ,6}
print(a)

# Add an element to a set using add().
a.add(9)
print(a)

# Add multiple elements using update().
a.update([1,5,4,6,8,2])
print(a)

# Remove an element using remove().
a.remove(9)
print(a)

# Remove an element using discard().
a.discard(1)
print(a)

# Remove a random element using pop().
a.pop()
print(a)


# Find the length of a set.
print(len(a))

# Check whether a value exists in a set.
if 5 in a:
    print("yes")
else:
    print("no")

# Check whether a set is empty.
print(set(a))
if len(a) == 0 :
    print("empty")
else:
    print("not")


# Medium Level

# Find the union of two sets.
a = {2,4,5,3,6,7}
b = {3,2,5,6,4,8}
print(a.union(b))

# Find the intersection of two sets.
print(a.intersection(b))

# Find the difference of two sets.
print(a.difference(b))

# Find the symmetric difference of two sets.
print(a.symmetric_difference(b))

# Check whether one set is a subset of another.
print(a.issubset(b))

# Check whether one set is a superset of another.
print(a.issuperset(b))

# Check whether two sets are disjoint. 
c = {10,11,13,14,15} 
d = {21,22,23,24,14}
print(c.isdisjoint(d))

# Remove all common elements from two sets.
print(c.symmetric_difference(d))

# Count unique elements in a list using a set.
a = [2,4,3,5,6,7,8,5]
count = len(set(a))
print("count = " , count)

# Convert a list into a set and print unique values.
a = [2,5,4,6,7,9,6,9,6]
b = set(a)

print(type(b))
print(b)
print(set(b))

