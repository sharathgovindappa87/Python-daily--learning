#Break, Continue and Pass in Python
#These are called loop control statements. They control how a loop executes.

#Python has three loop control statements:
#1. break
#2. continue
#3. pass

#1. Break statement
#The break statement is used to stop a loop immediately, even if the loop condition is still true.
for i in range(1, 6):
    if i == 3:
        break
    print(i)
    #op= 1
    #   2

    #Using break in a while loop:
    i = 1

while i <= 10:
    print(i)

    if i == 5:
        break

    i += 1

 #2. Continue statement
#The continue statement is used to skip the current iteration and move to the next iteration of the loop.

#Unlike break, it does not stop the entire loop.
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

   #Skip even numbers
   for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i)


  #3. Pass statement
#The pass statement does absolutely nothing.

#It is used as a placeholder when Python requires a statement, but you don't want to write the actual code yet.

#Example:  
for i in range(1, 6):
    if i == 3:
        pass
    print(i)

 #   Difference between break, continue and pass
#break	=Completely stops the loop.
#continue=	Skips the current iteration.
#pass=	Does nothing; execution continues normally.
