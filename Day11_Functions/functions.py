#Day 11 :Functions

#Declaring and Calling a Function
'''   # syntax
        # Declaring a function
            def function_name():
                code
                code
        # Calling a function
            function_name()
'''

#Function without Parameters
def generate_full_name():
    first_name = 'Abhishek'
    last_name = 'C M'
    space = ' '
    full_name = first_name + space + last_name
    print(full_name)
 
generate_full_name()#Calling function

#Function Returning a Value - Part 1
def add_two_numbers ():
    num_one = 2
    num_two = 3
    total = num_one + num_two
    return total

print(add_two_numbers())

#Function with Parameters
def greetings (name):
    message = name + ', welcome to Python for Everyone!'
    return message

print(greetings('Abhishek'))

def sum_of_numbers(n):
    total = 0
    for i in range(n+1):
        total+=i
    return total
print(sum_of_numbers(10)) # 55
print(sum_of_numbers(100)) # 5050

#Passing Multiple Parametrs
def calculate_age (current_year, birth_year):
    age = current_year - birth_year
    return age

print('Age: ', calculate_age(2025, 2002))

#Passing Arguments with Key and Value
def print_fullname(firstname, lastname):
    space = ' '
    full_name = firstname  + space + lastname
    return full_name
print(print_fullname(firstname = 'Kiccha', lastname = 'Sudeep'))

def add_two_numbers (num1, num2):
    total = num1 + num2
    return total
print(add_two_numbers(num2 = 3, num1 = 2)) # Order does not matter

#Function Returning a Value - Part 2

#Returning a string:
def print_full_name(firstname, lastname):
    space = ' '
    full_name = firstname  + space + lastname
    return full_name
print(print_full_name(firstname = 'Kiccha', lastname = 'Sudeep'))

#Returning a number:
def calculate_age (current_year, birth_year):
    age = current_year - birth_year
    return age;

print('Age: ', calculate_age(2025, 2002))

#Returning a boolean: 
def is_even (n):
    if n % 2 == 0:
        print('even')
        return True    # return stops further execution of the function, similar to break 
    return False
print(is_even(10)) # True
print(is_even(7)) # False

#Returning a list:
def find_even_numbers(n):
    evens = []
    for i in range(n + 1):
        if i % 2 == 0:
            evens.append(i)
    return evens
print(find_even_numbers(10))

#Function with Default Parameters
def greetings (name = 'Peter'):
    message = name + ', welcome to Python for Everyone!'
    return message
print(greetings())
print(greetings('Abhishek'))

#Arbitrary Number of Arguments
def sum_all_nums(*nums):
    total = 0
    for num in nums:
        total += num     # same as total = total + num 
    return total
print(sum_all_nums(2, 3, 5)) # 10

#Default and Arbitrary Number of Parameters in Functions
def generate_groups (team,*args):
    team = []
    for i in args:
        team.append(i)
    return team
print(generate_groups('Team-1','Asabeneh','Brook','David','Eyob'))

#Function as a Parameter of Another Function
#You can pass functions around as parameters
def square_number (n):
    return n * n
def do_something(f, x):
    return f(x)
print(do_something(square_number, 3)) # 27

