#Strings and String Methods in Python
#1. What is a String?
#A string is a sequence of characters enclosed within quotation marks (' ' or " ").

#Strings are used to store text, names, sentences, symbols, etc.
name = "Sharath"
city = 'Bangalore'
message = "Hello World"
#op = a = "Hello"
#b = 'Hello'
#c = """Hello World"""

#2. String Indexing
#Indexing means accessing individual characters in a string using their position.

#Python starts counting from 0, not 1.
name = "Sharath"

print(name[0]) #op= s
print(name[1]) #op= h
print(name[2]) #op= a

#Negative indexing:

#Negative indexing starts counting from the end of the string.
name = "Sharath"

print(name[-1]) #op= h
print(name[-2]) #op= t

#3. String Slicing
#Slicing means extracting a particular portion of a string.
#Syntax:
string[start:end:step]

#ex:
name = "Sharath"

print(name[0:4])
#op = Shar

name = "Sharath"

print(name[2:6])
#op = arat

#Using negative slicing:
name = "Sharath"

print(name[-4:-1])
#op= rat

#: Using step:
name = "Sharath"

print(name[0:7:2])
#op =Saa

#: Reverse a string:
name = "Sharath"

print(name[::-1])
#op= htarahS

# 4. String Concatenation:
#Concatenation means joining two or more strings together using the + operator.
first = "Hello"
second = "World"

result = first + " " + second

print(result)
#op = Hello World

#5.String Repetition
#The * operator is used to repeat a string multiple times.
name = "Hello "

print(name * 3)
#op = Hello Hello Hello

#6. String Immutability
#Strings in Python are immutable, which means their individual characters cannot be changed after the string is created.

name = "Sharath"

name[0] = "R"

print(name)
#op = TypeError



