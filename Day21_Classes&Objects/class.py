#Creating a Class

class ClassName:
    pass #placeholder, means "do nothing"

#Creating an object
class Dog:
    pass

my_dog = Dog() #create an object of Dog
print(type(my_dog))

class Car:
    pass

my_car = Car()
print(type(my_car))

#class constructor
# __init__ is a special method that runs aytomatically when you create an object.
class Dog:
    def __init__(self, name, age):
        self.name = name   # attribute
        self.age = age     # attribute

my_dog = Dog("Buddy",3)
print(my_dog.name)
print(my_dog.age)

class Car:
    def __init__(self,brand,year):
        self.brand = brand
        self.year = year

my_car1 = Car("Ford",1903)
my_car2 = Car("Ferrari",1947)
print(f'{my_car1.brand}:{my_car1.year}')
print(f'{my_car2.brand}:{my_car2.year}')

#Add Method to Dog
class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says: Woof!")
    
    def have_birthday(self):
        self.age += 1
        print(f"Happy birthda {self.name}! now {self.age} years old.")

my_dog = Dog("Buddy",3)
my_dog.bark()
my_dog.have_birthday()

#Add Method to Car
class Car:
    def __init__(self,brand,year):
        self.brand = brand
        self.year = year

    def description(self):
        print(f"This is a {self.brand} from {self.year}")

my_car1 = Car("Ford",1903)
my_car1.description()

my_car2 = Car("Ferrari",1947)
my_car2.description()

#Updating Attributes
print(my_dog.age)
my_dog.age = 5
print(my_dog.age)

# Complete Example
class Car:
    def __init__(self,brand,year,color):
        self.brand = brand
        self.year = year
        self.color = color
        self.mileage = 0 #default value

    def drive(self, km):
        self.mileage += km
        print(f"Driving {km} km. Total milage : {self.mileage}")

    def description(self):
        print(f"{self.color} {self.brand} from {self.year}, mileage: {self.mileage} km")

my_car3 = Car("Toyota", 2020, "red")
my_car3.description()
my_car3.drive(100)     
my_car3.description()


