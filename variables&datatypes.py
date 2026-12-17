#Variables in Python
#: A variable is a name used to store data or values in a program. The value can be used or changed whenever required.
#Example:
name = "Sharath"
age = 23
height = 5.10

print(name)  #o/p=Sharath
print(age)   #   23
print(height)#   5.10

#2. Rules for naming variables:
#- Variable names can contain letters, numbers and underscores.
#- Variable names cannot start with a number.
#- Spaces are not allowed.
#- Python is case-sensitive (name and Name are different).
#- Reserved keywords cannot be used as variable names.
#example:
# Valid variable names
name = "Sharath"
age = 23
student_name = "Rahul"
# Invalid variable names
# 2name = "Sharath"
# student name = "Rahul"

#Data Types in Python
#Definition: Data types specify the type of value stored in a variable.
#Python has several built-in data types.
#1. Integer (int):
#Stores whole numbers without decimal points.
age = 23
salary = 25000  

print(age)  
print(type(age))  
#o.p = 23
# <class 'int'>

#2.float (float):
#Stores numbers containing decimal points.
#ex:
height = 5.10
weight = 70.5

print(height)
print(type(height))
#o.p= 5.1
#<class 'float'>

#3.String (str):
#Stores text or a sequence of characters inside quotes.
name = "Sharath"
city = "Bangalore"

print(name)
print(type(name))
#op= Sharath
#  <class 'str'>

#4.Boolean (bool)
#Stores only two values: True or False.
#ex:
is_student = True
is_employed = False

print(is_student)
print(type(is_student))
#op= True
# <class 'bool'>

#5.List
#Stores multiple values in a single variable. Lists are changeable (mutable).
#ex:
fruits = ["Apple", "Banana", "Mango"]

print(fruits)
print(type(fruits))
#op= ['Apple', 'Banana', 'Mango']
#    <class 'list'>

#6.Tuple
#Stores multiple values in a single variable. Tuples cannot be changed after creation (immutable).
#ex:(10, 20, 30)
numbers = (10, 20, 30)

print(numbers)
print(type(numbers))
#op= (10, 20, 30)
#   <class 'tuple'>

#7.Set
#Stores unique values and does not maintain a guaranteed order.
#ex:
numbers = {10, 20, 30, 10}

print(numbers)
print(type(numbers))
#op= {10, 20, 30}
#   <class 'set'>

#8.Dictionary (dict)
#Stores data in key-value pairs.
#ex:
student = {
    "name": "Sharath",
    "age": 23,
    "city": "Bangalore"
}

print(student)
print(type(student))
#op= {'name': 'Sharath', 'age': 23, 'city': 'Bangalore'}
#    <class 'dict'>



