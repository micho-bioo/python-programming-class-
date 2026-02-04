number = -5 #Integer
second = 56.78 #Float
greeting = "Hey Hey" #String
ispythonfun = True #Boolean

# data structures - multiple values stored in a single varible 

languages = ["Python","PHP","Kotlin" ] #Array - deals with one datatype at a time (similar datatypes)

cars = ["Toyota", "Mercedes", "BMW", "Nissan", 21 ] #List - Ordered and changeable Toyota is index 0 mercedes is index 2 onwards

fruits = ("banana", "oranges", "apple", "pineapple") #Tuple - Ordered and Unchangeable

countries = {"Kenya", "France", "Germany", "Italy"} #Set - Unordered and unchangeable

studentinfo = {
    "Name" : "Derrick Michobio",
    "age" : 24,
    "course" : "Web Development",
    "nationality" : "Kenyan"
} #Dictionary





print(number)
print(second)
print(greeting)
print(ispythonfun)

print(languages)
print(cars)
print(fruits)
print(countries)
print(studentinfo)
print( "The student's course is" ,studentinfo["course"]) #Displaying one of the keys in a dictionary


# Typecasting - Converting one datatype to another
print(float(number))
print(int(second))


