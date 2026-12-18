#Conditional Statements in Python
#Definition: Conditional statements are used to make decisions in a program based on whether a condition is True or False.

#Python has four commonly taught conditional structures:
#1. if Statement
#Definition: The if statement executes a block of code only when the given condition is true.

age = 23

if age >= 18:
    print("You are eligible to vote")
#op=   You are eligible to vote 

#2. if-else Statement
#Definition: The if-else statement executes one block if the condition is true and another block if it is false.
age = 16

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
#op= you are not eligible to vote
 
#3. if-elif-else Statement
#Definition: The if-elif-else statement is used to check multiple conditions in a program.
    
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")
  #op=   Grade B

  #4.Nested if Statement
#Definition: A nested if statement means writing an if statement inside another if statement.
age = 23
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("You need a driving license")
else:
    print("You are underage")

#op=     You can drive