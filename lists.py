#Lists
#A list is a collection of multiple items stored in a single variable.
#Instead of creating separate variables for every value, we can store multiple values inside one list.
    
fruits = ["Apple", "Banana", "Mango", "Orange"]

print(fruits)
#op= ['Apple', 'Banana', 'Mango', 'Orange']

#2. Characteristics of Lists
#Python lists have five important characteristics.

#1. Ordered
#Lists maintain the order in which elements are inserted.
fruits = ["Apple", "Banana", "Mango"]

print(fruits)
#op= ['Apple', 'Banana', 'Mango']

#2. Mutable
#Lists are mutable, which means you can change their elements after creating them.
fruits = ["Apple", "Banana", "Mango"]

fruits[0] = "Orange"

print(fruits)
#op= ['Orange', 'Banana', 'Mango']

#3. Allows duplicate values
#Lists allow the same value to appear multiple times.

numbers = [10, 20, 10, 30, 20]

print(numbers)
#op= [10, 20, 10, 30, 20]

#4. Allows different data types
#A single list can contain different types of data.
data = [10, 10.5, "Sharath", True]

print(data)
#op= [10, 10.5, "Sharath", True]

#5. Dynamic size
#Lists can grow or shrink in size as needed.
numbers = [10, 20, 30]

numbers.append(40)

print(numbers)
#op= [10, 20, 30, 40]



#3. List Indexing
#Indexing means accessing individual elements using their position.

#Python starts counting from 0.
fruits = ["Apple", "Banana", "Mango", "Orange"]

print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[3])
#op= Apple
#op= Banana
#op= Mango
#op= Orange

#Negative indexing
#You can access elements starting from the end using negative indexing.
fruits = ["Apple", "Banana", "Mango", "Orange"]

print(fruits[-1])
print(fruits[-2])
#op= Orange
#op= Mango

#4. List Slicing
#Slicing means extracting a portion of a list.

#Syntax:
#list[start:stop:step]
#- start = Starting index.
#- end = Ending index (excluded).
#- step = Number of positions to move.

#ex:
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])
#op= [20, 30, 40]

#ex2:
numbers = [10, 20, 30, 40, 50]
print(numbers[:3])
#op= [10, 20, 30]

#ex3:
numbers = [10, 20, 30, 40, 50]
print(numbers[::-1])
#op= [50, 40, 30, 20, 10]
