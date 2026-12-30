#Dictionary:
#A dictionary is a collection of data stored in pairs:

# Key: The name or identifier.
# Value: The information associated with that key.

#Key	Value
#name	Sharath
#age	23
#city	Bangalore
#course	Computer Science

student = {
    "name": "Sharath",
    "age": 23,
    "city": "Bangalore",
    "course": "Computer Science"
}

print(student)
#op={'name': 'Sharath', 'age': 23, 'city': 'Bangalore', 'course': 'Computer Science'}


#2. Features of dictionaries
#1. Store information as key-value pairs.
#2. Mutable – you can change the data.
#3. Ordered – Python remembers the insertion order.
#4. Keys must be unique.
#5. Values can be duplicated.
#6. Keys must be immutable/hashable types, such as strings, numbers or tuples.
#7. Values can be any data type, including lists and other dictionaries.

student = {
    "name": "Sharath",
    "age": 23,
    "age": 24
}

print(student)
#{'name': 'Sharath', 'age': 24}



#Accessing dictionary values
#You can access a value using its key.

student = {
    "name": "Sharath",
    "age": 23,
    "city": "Bangalore"
}

print(student["name"])
print(student["age"])
print(student["city"])

#op =Sharath
     #23
     #Bangalore

#Using get()
#Another way to access values is the get() method.

student = {
    "name": "Sharath",
    "age": 23
}

print(student.get("name"))
print(student.get("age"))
print(student.get("salary"))
#op =Sharath
     #23
    #None
#student["salary"] → produces an error because the key doesn't exist.
# student.get("salary") → returns None instead of producing an error.



#4.Adding new elements
#You can add new key-value pairs by assigning a value to a new key.

student = {
    "name": "Sharath",
    "age": 23
}

student["city"] = "Bangalore"
student["course"] = "Computer Science"

print(student)
#op= {'name': 'Sharath', 'age': 23, 'city': 'Bangalore', 'course': 'Computer Science'}



#5. Updating existing values
#You can update a value by assigning a new value to an existing key.
student = {
    "name": "Sharath",
    "age": 23,
    "city": "Bangalore"
}

student["age"] = 24

print(student)
#op ={'name': 'Sharath', 'age': 24, 'city': 'Bangalore'}

#Using update()
#The update() method can update existing values and add new key-value pairs.

student = {
    "name": "Sharath",
    "age": 23
}

student.update({
    "age": 24,
    "city": "Bangalore"
})

print(student)

#op ={'name': 'Sharath', 'age': 24, 'city': 'Bangalore'}



#6. Removing elements
#There are several ways to remove information from a dictionary.
#A. pop()
#Removes a specific key and returns its value.

student = {
    "name": "Sharath",
    "age": 23,
    "city": "Bangalore"
}

student.pop("age")

print(student)
#op = {'name': 'Sharath', 'city': 'Bangalore'}


#B. popitem()
#Removes and returns the last inserted key-value pair.

student = {
    "name": "Sharath",
    "age": 23,
    "city": "Bangalore"
}

student.popitem()

print(student)

#op ={'name': 'Sharath', 'age': 23}


#C. del
#Deletes a specific key-value pair.

student = {
    "name": "Sharath",
    "age": 23,
    "city": "Bangalore"
}

del student["city"]

print(student)

#op = {'name': 'Sharath', 'age': 23}


#D. clear()
#Removes everything from the dictionary.

student = {
    "name": "Sharath",
    "age": 23
}

student.clear()

print(student)

#op = {}


#7. Important dictionary methods
#Let's understand the other methods you'll commonly encounter.
#A. keys()
#Returns all the keys.

student = {
    "name": "Sharath",
    "age": 23,
    "city": "Bangalore"
}

print(student.keys())
#op = dict_keys(['name', 'age', 'city'])


#B. values()
#Returns all the values.

print(student.values())
#op = dict_values(['Sharath', 23, 'Bangalore'])



#C. items()
#Returns all key-value pairs.

print(student.items())
#op = dict_items([('name', 'Sharath'), ('age', 23), ('city', 'Bangalore')])


#D. copy()
#Creates a shallow copy of a dictionary.
student = {
    "name": "Sharath",
    "age": 23
}

new_student = student.copy()

print(new_student)

#{'name': 'Sharath', 'age': 23}


#E. setdefault()
#Returns the value of a key if it exists. If the key doesn't exist, it adds the key with the specified default value.

student = {
    "name": "Sharath",
    "age": 23
}

student.setdefault("city", "Bangalore")

print(student)

#{'name': 'Sharath', 'age': 23, 'city': 'Bangalore'}


#F. fromkeys()
#Creates a new dictionary using a sequence of keys and one common value.
subjects = ["Python", "Java", "SQL"]

result = dict.fromkeys(subjects, 0)

print(result)

#op= {'Python': 0, 'Java': 0, 'SQL': 0}


#8. Looping through dictionaries
#You can use loops to access dictionary information.
#A. Loop through keys

student = {
    "name": "Sharath",
    "age": 23,
    "city": "Bangalore"
}

for key in student:
    print(key)

 #op =    name
          #age
          #city


#B. Loop through values
for value in student.values():
    print(value)

#Sharath
#23
#Bangalore


#C. Loop through both keys and values
#This is particularly useful.

for key, value in student.items():
    print(key, ":", value)
#op=
# name : Sharath
# age : 23
# city : Bangalore   


#9. Nested dictionaries
#A dictionary can contain another dictionary inside it.

students = {
    "student1": {
        "name": "Sharath",
        "age": 23
    },

    "student2": {
        "name": "Rahul",
        "age": 22
    }
}

print(students["student1"]["name"])
print(students["student2"]["age"])

#op = Sharath
   #   22



#10. Dictionary comprehension
#Just like list comprehension, Python supports dictionary comprehension.

numbers = [1, 2, 3, 4, 5]

squares = {n: n ** 2 for n in numbers}

print(squares)

#{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}


#11. Practical example: Employee details
#Let's combine what you've learned.

employee = {
    "name": "Sharath",
    "age": 23,
    "department": "IT",
    "salary": 25000
}

# Access information
print(employee["name"])

# Add new information
employee["city"] = "Bangalore"

# Update salary
employee["salary"] = 30000

# Remove age
employee.pop("age")

# Display all details
for key, value in employee.items():
    print(key, ":", value)


#op=
#    Sharath
#  name : Sharath
#  department : IT
#  salary : 30000
#  city : Bangalore



