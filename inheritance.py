#Inheritance is the process of a child class acquring members(Attributes and Behaviours) of the parent class
#Parent Class/Supper Class/Base Class
class Animal:
    isMammal = True

    def movement(self):
        print("Animal is moving")

#Child Class/Sub Class/Derived Class
# to enable inheritance you must mention the class that you are tring to inherit from 
class Duck(Animal): 
    hasFeathers = True

    def swim(self):
        print("The duck is swimming.")

    def sound(self):
        print("Quacks!!!!!")

class Cat(Animal):
    def meow(self):
        print("Meow!!  Meow!!  Meow!!")

#Creating objects
a = Animal()

d = Duck()
d.isMammal()
print(d.movement)


c = Cat()
