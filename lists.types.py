#List Methods in Python
#List methods are built-in functions used to add, remove, modify, search and organize elements in a list.

#A. Adding Elements
#1. append()
#Adds one element to the end of a list.
from operator import index


fruits = ["Apple", "Banana", "Mango"]

fruits.append("Orange")

print(fruits)

#op= ['Apple', 'Banana', 'Mango', 'Orange']
#append() adds only one item at a time.


#2. insert()
#Adds an element at a specific index position.
fruits = ["Apple", "Banana", "Mango"]

fruits.insert(1, "Orange")

print(fruits)
#op= ['Apple', 'Orange', 'Banana', 'Mango']
#- 1 is the index position.
#- "Orange" is the element being inserted.

#3. extend()
#Adds multiple elements from another iterable (such as another list) to the end of the existing list.
fruits = ["Apple", "Banana"]

fruits.extend(["Mango", "Orange"])

print(fruits)
#op= ['Apple', 'Banana', 'Mango', 'Orange']


#B. Removing Elements
#4. remove()
#Removes the first occurrence of a specified value.
fruits = ["Apple", "Banana", "Mango"]

fruits.remove("Banana")

print(fruits)
#op= ['Apple', 'Mango']

#5. pop()
#Removes and returns the last element of the list (or an element at a specified index
fruits = ["Apple", "Banana", "Mango"]
fruits.pop(1)

print(fruits)
#op= ['Apple', 'Mango']


#6. clear()
#Removes all elements from a list but keeps the list itself.

fruits = ["Apple", "Banana", "Mango"]

fruits.clear()

print(fruits)
#op= []

#7. del keyword
#del is not a list method. It is a Python keyword used to delete an element, a slice or even the entire list variable.
fruits = ["Apple", "Banana", "Mango"]

del fruits[1]

print(fruits)
#op= ['Apple', 'Mango']

#To delete the entire variable:
fruits = ["Apple", "Banana", "Mango"]

del fruits
#print(fruits)


#C. Searching and Counting
#8. index()
#Returns the index position of the first occurrence of a specified element.

fruits = ["Apple", "Banana", "Mango"]

print(fruits.index("Mango"))
#op= 2

#9. count()
#Counts how many times an element appears in a list.

numbers = [10, 20, 10, 30, 10]

print(numbers.count(10))
#op= 3

#D. Sorting and Reversing
#10. sort()
#Arranges list elements in ascending order by default.
numbers = [50, 10, 40, 20, 30]

numbers.sort()

print(numbers)
#op= [10, 20, 30, 40, 50]

#For descending order:
numbers = [50, 10, 40, 20, 30]
numbers.sort(reverse=True)

print(numbers)
#op= [50, 40, 30, 20, 10]


#11. reverse()
#Reverses the current order of elements. It does not sort them.
numbers = [10, 30, 20, 50, 40]

numbers.reverse()

print(numbers)
#op= [40, 50, 20, 30, 10]


#E. Copying Lists
#12. copy()

#Creates a shallow copy of an existing list.

a = [10, 20, 30]

b = a.copy()

print(b)
#op= [10, 20, 30]




#6. Built-in Functions Used with Lists
#Apart from list methods, Python provides several built-in functions that work with lists.
#Function:	
#len()	Returns the number of elements
#max()	Returns the largest element
#min()	Returns the smallest element
#sum()	Returns the sum of numeric elements
#sorted()	Returns a new sorted list
#any()	Returns True if at least one element is truthy
#all()	Returns True if all elements are truthy


#Example 1: len()
numbers = [10, 20, 30, 40]

print(len(numbers))
#op= 4

#Example 2: max()and min()
numbers = [10, 20, 30, 40]
print(max(numbers))
print(min(numbers))
#op= 40
#op= 10

#Example 3: sum()
numbers = [10, 20, 30, 40]
print(sum(numbers))
#op= 100

#Example 4: sorted()
numbers = [40, 10, 30, 20]
new_list = sorted(numbers)
print(new_list)
#op= [10, 20, 30, 40]



#7.Nested Lists
#A nested list is a list that contains other lists as its elements. It allows you to create multi-dimensional data structures.
#Example:
numbers = [[10, 20], [30, 40], [50, 60]]

print(numbers)

#op= [[10, 20], [30, 40], [50, 60]]

#Accessing elements in a nested list:
print(numbers[0])  # Output: [10, 20]
print(numbers[0])
print(numbers[1])

#op= [10, 20]
#op= [30, 40]



#8. List Comprehension
#List comprehension is a shorter way to create a new list using an existing iterable.

#Normal method:
numbers = []

for i in range(1, 6):
    numbers.append(i)

print(numbers)

#op= [1, 2, 3, 4, 5]

#List comprehension method:
numbers = [i for i in range(1, 6)]
print(numbers)
#op= [1, 2, 3, 4, 5]

#Creating a list of even numbers

#op = [2, 4, 6, 8, 10]

#for i in range(1, 11) generates numbers.
# if i % 2 == 0 selects only even numbers.


