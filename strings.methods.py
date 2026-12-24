#7. String Methods in Python
#String methods are built-in functions used to perform operations on strings, such as converting uppercase to lowercase, removing spaces, replacing characters, searching text, etc.

# the important string methods:
#A. Case Conversion Methods
1. upper()

#Converts all characters into uppercase.
name = "sharath"

print(name.upper())
#op = SHARATH

#2. lower()
#Converts all characters into lowercase.
name = "SHARATH"

print(name.lower())
#op = sharath

#3. title()
#Converts the first character of each word into uppercase.
name = "hello world"

print(name.title())
#op = Hello World

#4. capitalize()
#Converts only the first character of the string into uppercase and the remaining characters into lowercase.
name = "sHARATH gOWDA"

print(name.capitalize())
#op = Sharath gowda

#5. swapcase()
#Converts uppercase characters into lowercase and lowercase characters into uppercase.
name = "Sharath GOWDA"

print(name.swapcase())
#op = sHARATH gowda

#B. Space Removing Methods
#6. strip()

#Removes spaces from both the beginning and the ending of a string.
name = "  Sharath  "

print(name.strip())
#op = Sharath


#7. lstrip()

#Removes spaces from the left side.
name = "  Sharath  "

print(name.lstrip())
#op = Sharath

#8. rstrip()
#Removes spaces from the right side.
name = "  Sharath  "

print(name.rstrip())
#op = Sharath

#C. Searching Methods
#9. find()

#Returns the index position of the first occurrence of a specified character or substring.
name = "Sharath"

print(name.find("a"))
#op = 2

#10. index()

#Returns the index position of a specified character or substring.
name = "Sharath"

print(name.index("r"))
#op = 3

#11. count()

#Counts how many times a character or substring appears.
name = "banana"

print(name.count("a"))
#op = 3

#12. startswith()

#Checks whether a string starts with a specified value.
name = "Sharath"

print(name.startswith("Sha"))
#op = True

#13. endswith()

#Checks whether a string ends with a specified value.
name = "Sharath"

print(name.endswith("ath"))
#op = True

