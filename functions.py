#Function/Method - A block of code that performs a task within a program

# 1. Standard Lirary Functions/Inbuilt Functions - Already exsist

y = max(44, 34, 57, 67, 98)
print("The maximum value is", y )

x = min(56, 47, 83, 32, 100, 546)
print("The Minimum value is", x)

# 2. User Defined functions - Created and defined by the user 

def greeting(): #def is used to create 
    print("Hello World!")

greeting()   #Calling the user defined function 

# Parameters and Arguments

# Parameter is a variable 
# Argument is a value 
def add(num1, num2):  #num1 and num2 are the parameters
    print(num1 + num2)

add(34, 56)   #34 and 56 are the arguments
add(12, 89)
# N/B the number of arguments should always correspond the number of parameters

print()


def student(Name,Age,Course,Gender):
    print(Name,Age,Course,Gender)

student("James",24,"Web Development","Male")
student("Mary",22,"Full Stack","Female")
