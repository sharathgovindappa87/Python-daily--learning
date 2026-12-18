#1. Type Casting in Python
#Definition: Type casting is the process of converting one data type into another data type.
#Python provides built-in functions to convert data types.
#A. Integer Conversion (int()):
#Converts a compatible value into an integer.
# Type casting to integer
x = 10.8
y = int(x)

print(y)
print(type(y)) 
#op= 10
# <class 'int'>


#B. Float Conversion (float()):
#Converts a compatible value into a floating-point number.
# Type casting to float

x = 10
y = float(x)

print(y)
print(type(y))
#op= 10.0
#<class 'float'>

#C. string conversion(str()):
# Converts a comptibe value into a string.
#type casting to string
age= 8
x= str(age)

print(x)
print(type(x))
#op= 8
# <class 'str'>

#d. Boolean conversion:
# Converts a value into either true or false.
# type casting to boolean:
x = 1
y = bool(x)

print(y)
print(type(y))
#op= true
# <class'bool'>
#note:In Python, 0, 0.0, empty strings and empty collections are considered False. Most other values are considered True.

#E.List conversion(list())
# converts an iterable(such as string,tuple or set)into a list.
x=(10,20,30)
y=list(x)

print(y)
print(type(y))
#op= [10,20,30]
# <class'list'>

#F.Set Conversion (set())
#: Converts an iterable into a set. Duplicate elements are automatically removed.
x = [10, 20, 30, 10, 20]
y = set(x)

print(y)
print(type(y))
#op={10, 20, 30}
# <class 'set'>

#G.Dictionary Conversion (dict())
#Creates a dictionary from key-value pairs.
x = [("name", "Sharath"), ("age", 23)]
y = dict(x)

print(y)
print(type(y))
#op={'name': 'Sharath', 'age': 23}
# <class 'dict'>