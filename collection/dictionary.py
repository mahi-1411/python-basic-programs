# Create a dictionary with name, age, and city.
value = {
    "name" : "mahi",
    "age" : 19,
    "city" : "surat"
}
print(value)

# Print the value of a specific key.
print(value["city"])

# Add a new key-value pair to a dictionary.
value.update({"gender": "female"})
print(value)

# Update the value of an existing key. 
value.update({"age" : 18})
print(value)

# Remove a key from a dictionary.
value.pop("gender")
print(value)

# Check whether a key exists in a dictionary.
if "gender" in value:
    print("yes")
else:
    print("no")

# Print all keys of a dictionary.
print(value.keys())

# Print all values of a dictionary.
print(value.values())

# Print all key-value pairs.
print(value)

# Find the number of key-value pairs in a dictionary.
print(len(value))

#mediam level :=

# Count the frequency of each character in a string using a dictionary.
name = "maahi"
freq = {}
for i in name:
    if i in freq:
        freq[i]+=1
    else:
        freq[i] = 1
print(freq)

# Count the frequency of each word in a sentence.
name = "i am a good girl"
count = 0
for i in name:
    # if i == name:
        count+=1
print(count)

# Find the key with the maximum value.
dic = {
     
    "python" : 90,
    "java" : 80,
    "ai" : 100
}
print(dic)


# Find the key with the minimum value.
print(min(dic.values()))

# Merge two dictionaries. upadate 2 value merge kre 
value1 = {
   "name" :"mahi",
    "age" : 20
} 

value2 = {
    "marks" : 100,
    "grade" : "A"
}

value3 = {}

value3.update(value1)
value3.update(value2)

print(value3)

# Create a dictionary from two lists (keys and values).
key = ["name","age","grade"]
value = ["mahi",19,"A"]
result = dict(zip(key,value))
print(list(result))

# Sum all values in a dictionary.
dic = {

   "python" : 90,
   "java": 100
}
print(sum(dic.values()))

# Multiply all values in a dictionary.
print((dic.values()))

# Sort a dictionary by keys.
a = dict(sorted(dic.items()))
print(a)


