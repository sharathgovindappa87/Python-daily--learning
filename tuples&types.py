#Tuples and Tuple Methods in Python:
#A tuple is a collection of multiple elements stored in a single variable, just like a list.

#The main difference is that tuples are immutable, meaning you cannot change their elements after creating them.
#Tuples are created using round brackets ().
from symtable import Function


fruits = ("Apple", "Banana", "Mango")

print(fruits)
#op= ('Apple', 'Banana', 'Mango')
#- fruits is the variable.
#- () represents a tuple.
# Each element is separated by a comma.


#2. Characteristics of Tuples
#Tuples have five important characteristics.

#1. Ordered
#Tuples maintain the order in which elements are inserted.
numbers = (10, 20, 30, 40)

print(numbers)
#op= (10, 20, 30, 40)

#2. Immutable
#Once a tuple is created, you cannot directly modify, add or remove its elements.
numbers = (10, 20, 30)

numbers[0] = 100

print(numbers)
#op= TypeError: 'tuple' object does not support item assignment

#3. Allows duplicate values
numbers = (10, 20, 10, 30, 20)

print(numbers)
#op= (10, 20, 10, 30, 20)

#4. Allows different data types
data = (10, 10.5, "Sharath", True)

print(data)
#op= (10, 10.5, 'Sharath', True)

#5. Fixed elements
#Tuples cannot be resized after creation. However, you can create a new tuple and assign it to the same variable.
numbers = (10, 20, 30)

numbers = (40, 50, 60)

print(numbers)
#op= (40, 50, 60)



#3. Creating Tuples
#There are several ways to create tuples in Python.

a = (10, 20, 30)

print(a)
#op= (10, 20, 30)

#Example 2: Tuple without brackets
b = 10, 20, 30

print(b)
#op= (10, 20, 30)   

#Example 3: Single element tuple
c = (10,)

print(c)
#op= (10,)
#Because (10) is simply an integer inside brackets, not a tuple.
#To create a single-element tuple, you must include a comma.




#4. Tuple Indexing
#Indexing means accessing individual elements using their position.

#Python starts counting from 0.
fruits = ("Apple", "Banana", "Mango", "Orange")

print(fruits[0])
print(fruits[1])
print(fruits[2])
#op= Apple
#op= Banana 
#op= Mango

#Negative indexing
fruits = ("Apple", "Banana", "Mango", "Orange")

print(fruits[-1])
print(fruits[-2])
#op= Orange
#op= Mango


#5. Tuple Slicing
#Slicing means extracting a portion of a tuple.

#Syntax:
# tuple[start:stop:step]

numbers = (10, 20, 30, 40, 50)

print(numbers[1:4])
#op= (20, 30, 40)

#Example 2:
numbers = (10, 20, 30, 40, 50)

print(numbers[::-1])
#op= (50, 40, 30, 20, 10)
#This reverses the tuple and returns another tuple.



#6. Tuple Methods in Python
#Unlike lists, tuples have only two main built-in methods.
#1. count()
#Counts how many times a specified element appears in a tuple.
numbers = (10, 20, 10, 30, 10)

print(numbers.count(10))
#op= 3

#2. index()
#Returns the index position of the first occurrence of a specified element.
fruits = ("Apple", "Banana", "Mango", "Orange")

print(fruits.index("Mango"))
#op= 2
#Here, Mango is located at index 2.



#7. Built-in Functions Used with Tuples
#Python provides several built-in functions that work with tuples.
#Function	
#len()	Returns the number of elements
#max()	Returns the largest element
#min()	Returns the smallest element
#sum()	Returns the sum of numeric elements
#sorted()	Returns a new sorted list
#any()	Checks whether at least one element is truthy
##all()	Checks whether all elements are truthy

#Example 1: len()
numbers = (10, 20, 30, 40)  
print(len(numbers))
#op= 4

#Example 2: max() and min()
numbers = (10, 20, 30, 40)
print(max(numbers))
print(min(numbers))
#op= 40
#op= 10

#Example 3: sum()
numbers = (10, 20, 30, 40)
print(sum(numbers))
#op= 100    

#Example 4: sorted()
numbers = (40, 10, 30, 20)
new_list = sorted(numbers)  
print(new_list)
#op= [10, 20, 30, 40]


#8. Tuple Packing and Unpacking
#These are two important tuple concepts.

#1. Tuple Packing
#Packing means combining multiple values into a single tuple.
student = "Sharath", 23, "Bangalore"

print(student)
#op= ('Sharath', 23, 'Bangalore')

#2. Tuple Unpacking
#Unpacking means extracting values from a tuple and assigning them to variables.
student = ("Sharath", 23, "Bangalore")
name, age, city = student

print(name)
print(age)
print(city)
#op= Sharath
#op= 23
#op= Bangalore  



#9. Converting Lists into Tuples and Tuples into Lists
#Python allows you to convert between lists and tuples.


#List to tuple using tuple():
fruits = ["Apple", "Banana", "Mango"]

result = tuple(fruits)

print(result)
#op= ('Apple', 'Banana', 'Mango')

#Tuple to list using list():
fruits = ("Apple", "Banana", "Mango")
result = list(fruits)

print(result)
#op= ['Apple', 'Banana', 'Mango']



#10. Nested Tuples
#A nested tuple means a tuple inside another tuple.

numbers = ((10, 20), (30, 40), (50, 60))

print(numbers)
#op= ((10, 20), (30, 40), (50, 60))

#Accessing elements:
numbers = ((10, 20), (30, 40), (50, 60))

print(numbers[0])
print(numbers[1])

#op= (10, 20)
#op= (30, 40)

#To access an individual element:
numbers = ((10, 20), (30, 40), (50, 60))
print(numbers[0][1])
#op= 20
#- First [1] selects the second inner tuple (30, 40).
#- Second [1] selects 40.



#When should you use them?
#Tuple: When you want to keep a collection of elements unchanged.

