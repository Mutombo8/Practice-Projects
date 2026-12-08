# This is single line comment

'''This is a multiline comment
This is a a mulitline comment
'''
''' 
print()
print("---DECLARE A VARIABLE, ASSIGN A VARIABLE---") 
num = 10
print(num) #somename(somevariable) - method, function 

myname = "Tina Lowry" #Use double quotes or single quotes except for a contraction, ex. don't, isn't, I'll
print(myname)
print()

print("---FIND THE DATA TYPE---") 
print(f"{num} is a", type(num))
print(f"{myname} is a", type(myname))
print()

print("----REASSIGN A VARIABLE----") 
num = 100
print(num)
print()

print("----CONCATENATE STRING VARIABLES----")
fname = "Tina"
lname = "Lowry"
print(fname + ' '+ lname)

a1 = "It's a "
a2 = 'beautiful day !'
print(a1 + a2)
print()

print("---DATA TYPES: NUMERIC, STRING, BOOLEAN--")
#Numeric Data Type
#Integer: -5, 0, 1 - INT
#Float: 5.1, 10.0 - FLOAT
#Complex: 2+3j, -1 + 2j - COMPLEX
#String: "This is text" - OBJECT, STR
#Boolean: True, False - BOOLEAN
#Date: 2026-01-01 - DATE

num = 10 + 5
print(num)
print()


y = 10
x = 20 
z = x + y
print(z)

z1 = x * y #Multiplication
print(z1)
print(x/y) #Division
print(x**2) #Square
print(type(x))
print()

print("---DATA STRUCTURES---")
print()
# 4 types of data structures: List, Dictionary, Set, Tuple
print("LIST")
##List - [...] unordered values with different data types with brackets. Any data types:integers, floats, strings, other lists
fruit = ["orange","apple","kiwi","pear","grapes","banana"]
print(fruit)
print()
print(fruit[1]) #using index (this is the position of the value)
print(fruit[3])
print(fruit[-1])
print()
print(fruit[1:4]) #slicing index
print()
print(fruit[2:])
print()
print(fruit[:3])
print()

print("DICTIONARY")
#Dictionary - Key-value pair - curly braces
print()
d = {1: 'House', 2:'Condo', 3:'Apartment', 4:'Tent', 5:'Yurt'}
print(d)
print()
print(d[4])
print()
print(d.keys())
print()
print(d.values())

print()
print("Set")
#Set - {...} Unordered values that may be unique
s = {12,15,34,12,12,10,55,100}
print(s)
print(list(s)[3])
print()


print("Tuple")
#Tuple - sequenced values, immutable, different data types
t = ('car', 10, 10+20)
print(t)
'''

print("---WORKING WITH VALUES IN A DATA STRUCTURE")
print()
fruit = ["orange","apple","kiwi","pear","grapes","banana"]
#append the list
fruit.append('cherry')
print(fruit)
print()
#"pop" to remove from the list OR "remove" to remove from a list (fruit.remove('grapes'))
print(fruit.pop(-2))
print(fruit)
print()

#Insert a value by index
fruit.insert(2,"mango")
print(fruit)

#Reverse the order of values
fruit.reverse()
print(fruit)

