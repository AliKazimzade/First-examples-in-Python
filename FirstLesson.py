# 1)First steps in Python "Printing and Variables"
print("Ali Kazimzade")
variableA = 1 
print (variableA)

# 2)Integer data as a string
stringData = "5"
print (stringData)

# 3)A Variable accepts the last value which you had assigned
a = 5
a = "Ali"
print (a)

# 4)Lists and Tuples in Python
cities = ['Baku', 'Shanghai', 'Miami', 'LosAngeles']
# You can call any of list element with element indexes
# A1 Level of Task: Lets call first and last elements from cities list
print (cities[0])
print (cities[3])

# 5)if you cannot even see the list elements but 
# you just have to print last element of the list...
print(cities[-1])
print(cities[-2])

# 6)if you want to know length of the list... (len keyword)
print(len(cities)) #There are 4 elements in that list 

# 7)list index out of range -
# Because of index doesn't exist (You cannot leave from the list's boundaries)
print(cities[5])

# Task : Changing last element of the list
cities[-1] = 'Ankara'
print(cities)

# calling a character as a list element
name = "Zeynal"
print(name[0])

#but you cannot change characters with list commands on a value
name[0] = "O" # str object doesn't support item assignment#

#Here's the exact method (interpolation method)
name2 = "Ali"
surname2 = "Kazimzade"
interpolation = name2 + " " + surname2
print(interpolation)