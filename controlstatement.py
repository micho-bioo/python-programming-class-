#Voter Validation
age = int(input("Enter your age:"))

if age >= 18:
    print("You are qualified to be a voter")
    
else:
    print("You are not eligilbe to be a voter") 

print()      

# A program to check for the largest number among three numbers 
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
num3 = int(input("Enter third number:"))

if num1 > num2 and num1 > num3 :
    print(num1, "is the largest number")

elif num2 > num1 and num2 > num3:
    print(num2,"is the largest number")

else:
    print(num3,"is the largest number") #you don't have to pass the final condition

print()





