'''
Encapsulation(Data Hiding & Privacy)
    Encapsulation means hiding internal details and controlling how data is accessed and modified.

    Why Encapsulation?
        Protect data - Prevent accidental changes
        Control access - Validate data before setting
        Hide complexity - User doesn't need to know internal workings
        Maintain integrity - Keep data consistent

    Type        Syntax          Access
    Public      self.name       Everywhere
    Protected   self._name      suggestion only
    Private     self.__name     only inside class
'''
#Public Attributes (Default)
class Person:
    def __init__(self, name, age):
        self.name = name  # Public
        self.age = age    # Public

person = Person("Alice", 25)
print(person.name)  # Alice Can access
person.age = -5     # Problem! Can set invalid data
print(person.age)   # -5 (This shouldn't be allowed!)

#Protected Attributes (Single Underscore _)
class Person:
    def __init__(self, name, age):
        self._name = name  # Protected (by convention)
        self._age = age    # Protected (by convention)

person = Person("Alice", 25)
print(person._name)  # Alice (still works, but you "shouldn't" do this)
person._age = -5     # Still works! (underscore doesn't prevent access)

#Private Attributes (Double Underscore __)
class Person:
    def __init__(self, name, age):
        self.__name = name  # Private
        self.__age = age    # Private

person = Person("Alice", 25)
print(person.__name)  #AttributeError: 'Person' object has no attribute '__name'


