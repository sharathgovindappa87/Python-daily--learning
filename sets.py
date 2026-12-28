#Set:
#A set is a collection of unique elements stored in a single variable.
#Sets are created using curly brackets {}.

#Unlike lists and tuples, sets do not allow duplicate elements.
fruits = {"Apple", "Banana", "Mango", "Orange"}

print(fruits)
#op= {'Apple', 'Banana', 'Mango', 'Orange'}

#ex2:
numbers = {10, 20, 10, 30, 20, 40}

print(numbers)
#op= {40, 10, 20, 30}
#Sets are unordered, meaning the elements do not have a specific order and cannot be accessed using an index.


#2. Characteristics of Sets
Python sets have five important characteristics.

#1. Unordered
#Sets do not maintain a guaranteed insertion order.
numbers = {10, 20, 30, 40}

print(numbers)


#mutable:
#Sets are mutable, meaning you can add or remove elements after the set is created.
#ex:
fruits = {"Apple", "Banana", "Mango"}
print(fruits)

#Adding an element to the set
fruits.add("Orange")
print(fruits)

#Removing an element from the set
fruits.remove("Banana")
print(fruits)


#3. no duplicates:
#Sets do not allow duplicate elements.
#ex:
numbers = {10, 20, 10, 30, 20, 40}
print(numbers)  
#op= {40, 10, 20, 30}


#4 no indexing or slicing:
#Sets do not support indexing or slicing because they are unordered collections.
numbers = {10, 20, 30}

print(numbers[0])
#op= TypeError: 'set' object is not subscriptable


#5  Set elements must be hashable
#Sets can contain immutable, hashable values such as integers, strings and tuples.
#They cannot directly contain mutable lists, dictionaries or other sets.
data = {10, "Sharath", (20, 30)}

print(data)
# this is valid because all elements are hashable.
#but:
data = {10, [20, 30]}
# this will raise an error because lists are mutable and not hashable.


#Creating Sets
#There are different ways to create sets.

#Example 1: Normal set
numbers = {10, 20, 30}

print(numbers)

#Example 2: Using set()
numbers = set([10, 20, 30])

print(numbers)
#op= {10, 20, 30}

#Example 3: Empty set
#To create an empty set, you must use the set() constructor. Using {} creates an empty dictionary instead.
a = set()

print(type(a))
#op= <class 'set'>

#{} = Empty dictionary.
#set() = Empty set.


#4. Adding Elements to Sets
#Python provides two important methods to add elements.
#1. add()
#Adds one element to a set.
fruits = {"Apple", "Banana", "Mango"}

fruits.add("Orange")

print(fruits)
#op= {'Apple', 'Banana', 'Mango', 'Orange'}
#add() adds only one element.


#2. update()
#Adds multiple elements to a set.
fruits = {"Apple", "Banana", "Mango"}
fruits.update(["Orange", "Grapes", "Pineapple"])
print(fruits)
#op= {'Apple', 'Banana', 'Mango', 'Orange', 'Grapes', 'Pineapple'}


#5. Removing Elements from Sets
#Python provides four important methods to remove elements.
#1. remove()
#Removes a specified element.
numbers = {10, 20, 30, 40}

numbers.remove(20)

print(numbers)
#op= {40, 10, 30}

#2. discard()
#Removes a specified element. If the element does not exist, it does nothing (no error).
numbers = {10, 20, 30, 40}

numbers.discard(20)

print(numbers)
#op= {40, 10, 30}

#3. pop()
#Removes and returns an arbitrary element from the set. Since sets are unordered, you cannot
numbers = {10, 20, 30, 40}

result = numbers.pop()

print(result)
print(numbers)
#op= 10
#    {20, 30, 40}   


#4. clear()
#Removes all elements from the set.

numbers = {10, 20, 30, 40}

numbers.clear()

print(numbers)
#op= set()



