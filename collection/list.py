name = ["mahi","jeni","jensi","jenisha","jensi"]

fruits = ["apple","orange","banana","cherry","dragonfruit"]

number = [0,1,4,5,6,7,3,9,4]

print(name)

#change
name[0]="shaili"
print(name)

#type
print(type(name))

#slicing 
print(name[1:3])

#append -> add karva mate
name.append("harshal")
print(name)

# clear
# name.clear()
# print(name)
#count -> how many type are use
print(name.count("jensi"))

#extend
name.extend(fruits)
print(name)

#index
x = name.index("jenisha")
print(x)

#insert -> anywhere name is insert and give the possition
name.insert(0 , "mahi")
print(name)

#reverse
name.reverse()
print(name)

#sort
number.sort()
print(number)
name.sort()
print(name)

#remove
name.remove("jensi")
print(name)

#pop
name.pop(0)
print(name)

#len
len(name)
print (len(name))

name = ["mahi","jeni","jensi","jenisha","krina","jensi"]
number = [1,4,3,5,7,6,7,8]
print(name)

name[1]="palsi"
print(name)

count = name.count("jensi")
print(count)

index = name.index("jenisha")
print(index)

name.extend(number)
print(name)

name.insert(1,"drashti")
print(name)

name.reverse()
print(name)

number.sort()
print(number)

name.sort()
print(name)

name.remove("mahi")
print(name)

name.pop(1)
print(name)


print(number)
print(max(number))
print(min(number))
print(sum(number))
a = sum(number) // len(number)
print(a)

number = [1, 2, 3, 4, 5, 6, 7, 9, 8]

count = 0
count1 = 0

for i in number:
    if i % 2 == 0:
        count = count + 1
    else:
        count1 = count1 + 1

print("Even numbers =", count)
print("Odd numbers =", count1)

list = ["mahi","jensi","jeni","khushi","jensi"]

name = input("enter the name :-")
for i in list:
    if name == i:
        print ("this is given list")
        break
else:
        print("this is not in list")

list.reverse()
print(list)

count = list.count("jensi")
print(count)

list = [1,3,4,2,5,4,3]

list1=[2,5,3,6,7,8]

list.sort()
print(list)

print("seconed element",list[-2])
print(list[1])
list.remove(3)

print(list)

print(list[0])

print(len(list))

print(list[0:3:1])

print(list[-1:-8:-1])
print(list.copy())
list3 = list +list1
print(list3)

list.append(1)
print(list)

list.insert(5,2)
print(list)

list.remove(3)
print(list)

list.pop(5)
print(list)

number=list[0]
print(number)

number = list.count(4)
print(number)

list.sort()
print(list)

list.sort(reverse = "True")
print(list)

list.sort()
print(list)

print(max(list))

print(list[-3])

print(min(list))

print(list[1])

print(sum(list)//2)

list.remove(4)

print(list)





