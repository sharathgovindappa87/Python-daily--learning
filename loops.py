#Loops in Python (for and while)
#What are loops?
#Loops are used to execute a block of code repeatedly without writing the same code again and again.
#For example, suppose you want to print numbers from 1 to 5.

#Without a loop:
print(1)
print(2)
print(3)
print(4)
print(5)

#Using a loop:
for i in range(1, 6):
    print(i)

    #Python has two main types of loops:
#1. for loop
#2. while loop
#1. For loop
#A for loop is used when you want to repeat something for a specific sequence or a known number of times.
    for i in range(5):
    print("Hello")
    #op= Hello
#Hello
#Hello
#Hello
#Hello

#Printing numbers:
for i in range(1, 6):
    print(i)

 #Printing even numbers  
  for i in range(2, 11, 2):
    print(i)


 #: Loop through a string
name = "Sharath"

for i in name:
    print(i)

#2. While loop
#A while loop executes a block of code repeatedly as long as the given condition is True.
i = 1

while i <= 5:
    print(i)
    i += 1

#3. Difference between for and while loop
#For loop	While loop
#Used to iterate over a sequence.    	Used to repeat while a condition is true.
#Commonly used when iterations are known.	Commonly used when iterations are unknown.
#Uses range() frequently.	Uses a condition.
#Automatically moves to the next item.	Usually requires manual updating.

#4. Infinite loop
#An infinite loop is a loop that never stops because its condition always remains True.
while True:
    print("Hello")

#5. Nested loops
#A nested loop means writing one loop inside another loop.

for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)

#6. Loop control statements
#Python has three important loop control statements:

#1. break
#Stops the loop immediately. 
for i in range(1, 6):
    if i == 3:
        break
    print(i)

#  2. continue
#Skips the current iteration and moves to the next iteration.
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

3. pass
#Does nothing. It is used as a placeholder when you don't want to write code inside a block yet.
for i in range(1, 6):
    if i == 3:
        pass
    print(i)
    