'''
Inheritance(Parent & Child Classes)
    Inheritance lets you create a new class based on an existing class. the new class inherites all attributes and methods from parents!

    Why use Inheritance?
        Reuse code - Don't repeat yourself
        Organize related classes - Create hierarchies
        Extend functionality - Add new features to existing classes
'''


#Simple Multiple Inheritance
class Father:
    def skills(self):
        print("Gardening, Programming")

class Mother:
    def skills(self):
        print("Cooking, Teaching")

class Child(Father, Mother):  # Inherits from both
    pass


child = Child()
child.skills()  # Gardening, Programming (from Father - first parent)

#Accessing Both Parents
class Father:
    def father_skills(self):
        print("Father: Gardening, Programming")

class Mother:
    def mother_skills(self):
        print("Mother: Cooking, Teaching")

class Child(Father, Mother):
    def own_skills(self):
        print("Child: Gaming, Drawing")


child = Child()
child.father_skills()  # Father: Gardening, Programming
child.mother_skills()  # Mother: Cooking, Teaching
child.own_skills()     # Child: Gaming, Drawing

#__init__ with Multiple Parents
    #Multiple inheritance means a class can inherit from more than one parent class!

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Employee:
    def __init__(self, employee_id, salary):
        self.employee_id = employee_id
        self.salary = salary

class Manager(Person, Employee):
    def __init__(self, name, age, employee_id, salary, department):
        Person.__init__(self, name, age)
        Employee.__init__(self, employee_id, salary)
        self.department = department
    
    def info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"ID: {self.employee_id}")
        print(f"Salary: ${self.salary}")
        print(f"Department: {self.department}")


manager = Manager("Alice", 35, "E123", 75000, "IT")
manager.info()

#Multiple Inheritance
class ElectricEngine:
    def __init__(self, battery_capacity):
        self.battery_capacity = battery_capacity
    
    def charge(self, kwh):
        self.battery_capacity += kwh
        print(f"Charged {kwh} kWh. Battery: {self.battery_capacity} kWh")


class PetrolEngine:
    def __init__(self, fuel_capacity):
        self.fuel_capacity = fuel_capacity
    
    def refuel(self, liters):
        self.fuel_capacity += liters
        print(f"Refueled {liters}L. Fuel: {self.fuel_capacity}L")


class HybridCar(ElectricEngine, PetrolEngine):
    def __init__(self, model, battery_capacity, fuel_capacity):
        self.model = model
        ElectricEngine.__init__(self, battery_capacity)
        PetrolEngine.__init__(self, fuel_capacity)
    
    def status(self):
        print(f"Model: {self.model}")
        print(f"Battery: {self.battery_capacity} kWh")
        print(f"Fuel: {self.fuel_capacity}L")

print()
car = HybridCar("Toyota Prius", 50, 40)
car.status()
car.charge(20)
car.refuel(10)
car.status()
