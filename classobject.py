#Class - Is a blueprint of an aboject
#Object -  Is an instance (example) of a class 

# start of class 
class Employee :
    #Attributes/Characteristic/Variables
    name = "Jane"
    position = "HR"
    gender = "Female"
    salary = 56000


    #Behaviour/Methods/Function
    def movement(self):
        print("Employee is walking")

    def work(self):
        print("Employee is working")    

# start of object
employee1 = Employee()  #creating an Object/Instance of a class
print("Employee1 is a ",employee1.gender)
employee1.movement()
employee2 = Employee()
print("Employee2 salary is",employee2.salary)
employee3 = Employee()

