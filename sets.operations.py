#Set Operations:
#Set operations are used to compare two or more sets and find their common or different elements.

#four major set operations:
#1 Union
#2. Intersection
#3. Difference
#4. Symmetric difference

#union()
#Union combines all unique elements from two sets.

#symbol = |
#method = union()

#ex:
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A | B)
#op= {10, 20, 30, 40, 50, 60}

#can also use the method:
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A.union(B))
#op= {10, 20, 30, 40, 50, 60}


#intersection()
#Intersection finds the common elements between two sets.

#symbol = &
#method = intersection()

#ex:
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A & B)
#op= {30, 40}

#can also use the method:
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A.intersection(B))
#op= {30, 40}   


#difference()
#Difference finds the elements that are present in one set but not in the other.

#symbol = -
#method = difference()

#ex:
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A - B)
#op= {10, 20}

#can also use the method:
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A.difference(B))
#op= {10, 20}   

#symmetric_difference()
#Symmetric difference finds the elements that are present in either of the sets but not in both.
#symbol = ^
#method = symmetric_difference()
#ex:
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A ^ B)
#op= {10, 20, 50, 60}

#can also use the method:
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A.symmetric_difference(B))
#op= {10, 20, 50, 60}




#Important Set Methods:
#1. issubset()
#issubset() checks if all elements of one set are present in another set. It returns True if the set is a subset, otherwise False.
#ex:
A = {10, 20, 30}
B = {10, 20, 30, 40, 50}

print(A.issubset(B))
#op= True


#2. issuperset()
#issuperset() checks if all elements of another set are present in the current set. It returns True if the set is a superset, otherwise False.
#ex:
A = {10, 20, 30, 40, 50}
B = {10, 20, 30}

print(A.issuperset(B))
#op= True


#3. isdisjoint()
#isdisjoint() checks if two sets have no elements in common. It returns True if the sets are disjoint, otherwise False.
#ex:
A = {10, 20, 30}
B = {40, 50, 60}

print(A.isdisjoint(B))
#op= True


#4. copy()
#copy() creates a shallow copy of the set. It returns a new set with the same elements.
#ex:
A = {10, 20, 30}
B = A.copy()
print(B)
#op= {10, 20, 30}


#5.update()
#update() adds elements from another set or iterable to the current set. It modifies the original set.
#ex:
A = {10, 20, 30}
B = {40, 50, 60}
A.update(B)
print(A)
#op= {10, 20, 30, 40, 50, 60}


#6. intersection_update()
#intersection_update() updates the current set with the intersection of itself and another set. It modifies the original set.
#ex:    
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
A.intersection_update(B)
print(A)
#op= {30, 40}   


#7. difference_update()
#difference_update() updates the current set with the difference of itself and another set. It modifies the original set.
#ex:
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
A.difference_update(B)
print(A)
#op= {10, 20}   


#8. symmetric_difference_update()
#symmetric_difference_update() updates the current set with the symmetric difference of itself and another set  
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

A.symmetric_difference_update(B)

print(A)

#op={10, 20, 50, 60}
