# A program that checks if a number is an odd or even number 

number = int(input("Enter a number "))

if number%2 == 0:
    print(number, "is even")

elif number == 0 :
    print(number,"is neutral")

else:
    print(number, "is odd")    

print()   
     
# A program that checks for a leap year

year = int(input("Enter a year: "))

if year%4 == 0:
    print(year, "is a leap year")

else:
    print(year, "is not a leap year")

print()

# A program that runs a grade evaluation

marks = int(input("Enter your marks: "))

if marks >=80:
    print("Your grade is : A")

elif marks >=60:
    print("Your grade is : B")

elif marks >=40:
    print("Your grade is : C")

else:
    print("Your grade is : D")

print()

# A program that calculates your BMI

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

sroot = height * height

BMI = weight/sroot

print(BMI)

