#Operators:
#1. Arithmetic Operators
#Arithmetic operators are used to perform mathematical calculations.
a = 10
b = 5

print(a + b)  # Addition = 15
print(a - b)  # Subtraction = 5
print(a * b)  # Multiplication = 50
print(a / b)  # Division = 2.0
print(a % b)  # Modulus = 0
print(a // b) # Floor division = 2
print(a ** b) # Exponentiation = 100000

#2.Comparison Operators
# Comparison operators compare two values and return either True or False.
print(a == b)  # Equal to
print(a != b)  # Not equal to
print(a > b)   # Greater than
print(a < b)   # Less than
print(a >= b)  # Greater than or equal to
print(a <= b)  # Less than or equal to
#op=False
#True
#True
#False
#True
#False

#3.Assignment Operators
#Assignment operators are used to assign values to variables or update their existing values.
x = 10

x += 5
print(x)  # 15

x -= 3
print(x)  # 12

x *= 2
print(x)  # 24

x /= 4
print(x)  # 6.0

#4.Logical Operators
# Logical operators are used to combine multiple conditions and return Boolean values (True or False).
#Operator	Meaning
#and	= True if both conditions are true
#or	=True if at least one condition is true
#not	=Reverses the result

a = 10
b = 5

print(a > 5 and b < 10)#op= true
print(a > 15 or b < 10)#op=true
print(not(a > 5))#op=false

#5.Bitwise Operators
#Bitwise operators perform operations on the binary (0s and 1s) representation of numbers.
a = 5
b = 3

print(a & b)  # AND . op= 1
print(a | b)  # OR. op=  7
print(a ^ b)  # XOR . op= 6
print(~a)     # NOT . op= -6
print(a << 1) # Left shift . op= 10
print(a >> 1) # Right shift. op= 2

#6.Membership Operators
# Membership operators check whether a value exists in a sequence or collection.
fruits = ["Apple", "Banana", "Mango"]

print("Apple" in fruits) #op= true
print("Orange" not in fruits) #op= true
#in = Checks whether a value exists
#not in = Checks whether a value does not exist

#7.Identity Operators
# Identity operators check whether two variables refer to the same object in memory.

a = [10, 20, 30]
b = a
c = [10, 20, 30]

print(a is b)#op= true
print(a is c)#op= false
print(a == c)#op= true
# is checks whether two variables refer to the same object.
# == checks whether their values are equal.


