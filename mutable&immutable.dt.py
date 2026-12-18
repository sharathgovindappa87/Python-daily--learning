#Mutable and Immutable Data Types:
#Mutable and immutable describe whether an object's value can be changed after it is created.

#A.Mutable Data Types:
#Mutable data types are those whose values can be modified after creation without creating a new object.
#ex:list,dictionary and set.
#1.List:
fruits = ["Apple", "Banana", "Mango"]

fruits[0] = "Orange"

print(fruits)
#op= ['Orange','Banana','Mango']

#2.dictionary:
student={"name":"sharath","age":23}
student["age"]=33
print(student)
#op= {'name': 'Sharath', 'age': 33}

#B.Immutable Data Types
#Definition: Immutable data types are those whose values cannot be modified after creation.
#Ex: Integer, Float, String, Boolean and Tuple.
#1.string:
name= "sharath"
name= "bharath"
print(name)

#2.tuple:
numbers = (10, 20, 30)
#numbers=[0]=50 - this would cause an error:
print(numbers)
#op= (10,20,30)

