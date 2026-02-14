#Day2: 30 Days of python programming'

# Variables in Python

first_name = 'Abhishek'
last_name = 'C.M'
full_name = 'Abhishek C M'
country = 'India'
city = 'Bellary'
age = 23
year = 2026
is_married = False
is_true = True
is_light_on = True

#Check the data type of all your variables using type() built-in function
print()
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_light_on))
print(type(is_married))
print(type(is_true))

#Using the len() built-in function, find the length of your first name
print()
print(len(first_name))

#Compare the length of your first name and your last name
print()
print(len(first_name)==len(last_name))

#Declare 5 as num_one and 4 as num_two
num_one = 5
num_two = 4

#Add num_one and num_two and assign the value to a variable total
total = num_one + num_two

#Subtract num_two from num_one and assign the value to a variable diff
diff = num_two - num_one

#Multiply num_two and num_one and assign the value to a variable product
product = num_two * num_one

#Divide num_one by num_two and assign the value to a variable division
division = num_one / num_two

#Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
remainder = num_two % num_one

#Calculate num_one to the power of num_two and assign the value to a variable exp
exp = num_one ** num_two

#Find floor division of num_one by num_two and assign the value to a variable floor_division
floor_division = num_one // num_two

'''
The radius of a circle is 30 meters.
    1.Calculate the area of a circle and assign the value to a variable name of area_of_circle
    2.Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
    3.Take radius as user input and calculate the area.
'''

radius = 30
area_of_circle = (3.145 * (radius ** 2))
circum_of_circle = (2 * 3.145 * radius)

radius1 = float(input("Enter the Radius of Circle : "))
area_of_circle = (3.145 * (radius1 ** 2))
print("Area of Circle is:", area_of_circle)

#Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names
first_name = input("Enter Your First Name : ")
last_name = input("Enter Your Last Name: ")
country = input("Enter Your Country: ")
age = int(input("Enter Your age: "))
