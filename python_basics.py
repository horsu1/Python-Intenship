
# Variable Names
myvar = "Kofi"
_my_var = "Kofi"
my_var = "Kofi"
myVar = "Kofi"
MYVAR = "Kofi" 
myvar3 = "Kofi"
# Camel Case
myFirstChoice = "St James Seminary"

#Pascal case
MySecondChoice = "St Hubert Seminary"

#Snake Case
my_third_choice = "OWASS"

# #Many Values to Multiple variables
x, y, z = "Python", "JavaScript", "TypeScript"
print(x)
print(y)
print(z)

#One value to multiple variables
a = b = c = "HTML"
print(a)
print(b)
print(c)

fruits = ["apple", "banana", "mango"]
q, r, s = fruits
print(q)
print(r)
print(s)

x = "Python is the best"
print(x)

x = "Python"
y = "is"
z = "the best"
print(x + y + z)

x = "home"

# global variables
def myfunc():
    x = "favourite"
    print("Python is my " + x)
myfunc()
print("Python is my " +  x)