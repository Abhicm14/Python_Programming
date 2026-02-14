#Declare a function add_two_numbers. It takes two parameters and it returns a sum.
def add_two_numbers(num1,num2):
    total = num1 + num2
    return total

print(add_two_numbers(5,5))
print(add_two_numbers(5.5,5.3))

#Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.
def area_of_circle (r):
    PI = 3.14
    area = PI * r ** 2
    return area

print(area_of_circle(10))
print(area_of_circle(100))

#Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. Check if all the list items are number types. If not do give a reasonable feedback.
def add_all_nums(*args):
    total = 0
    for item in args:
        if not isinstance(item, (int, float)):
            return f"Invalid item: '{item}' is not a number."
        total += item
    return total
print(add_all_nums(1, 2, 3))              # Output: 6
print(add_all_nums(5, 2.5, 7))            # Output: 14.5
print(add_all_nums(1, 'a', 3))            # Output: Invalid item: 'a' is not a number.
print(add_all_nums())                     # Output: 0 (no inputs)

#Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. Write a function which converts °C to °F, convert_celsius_to-fahrenheit.
def convert_celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

print(convert_celsius_to_fahrenheit(0))    # Output: 32.0
print(convert_celsius_to_fahrenheit(100))  # Output: 212.0
print(convert_celsius_to_fahrenheit(-40))  # Output: -40.0

#Write a function called check-season, it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer.
def check_season(month):
    # Normalize input to lowercase for comparison
    month = month.lower()

    if month in ['december', 'january', 'february']:
        return 'Winter'
    elif month in ['march', 'april', 'may']:
        return 'Spring'
    elif month in ['june', 'july', 'august']:
        return 'Summer'
    elif month in ['september', 'october', 'november']:
        return 'Autumn'
    else:
        return 'Invalid month name'

print(check_season("March"))      # Output: Spring
print(check_season("july"))       # Output: Summer
print(check_season("November"))   # Output: Autumn
print(check_season("Hello"))      # Output: Invalid month name

#Write a function called calculate_slope which return the slope of a linear equation
def calculate_slope(x1, y1, x2, y2):
    if x2 - x1 == 0:
        return "Undefined (vertical line)"
    slope = (y2 - y1) / (x2 - x1)
    return slope

print(calculate_slope(0, 0, 4, 8))      # Output: 2.0
print(calculate_slope(2, 3, 2, 7))      # Output: Undefined (vertical line)
print(calculate_slope(1, 1, 5, 5))      # Output: 1.0

#Quadratic equation is calculated as follows: ax² + bx + c = 0. Write a function which calculates solution set of a quadratic equation, solve_quadratic_eqn.
def solve_quadratic_eqn(a, b, c):
    # Calculate the discriminant
    discriminant = b**2 - 4*a*c
    
    if discriminant > 0:
        # Two distinct real roots
        x1 = (-b + discriminant**0.5) / (2*a)
        x2 = (-b - discriminant**0.5) / (2*a)
        return (x1, x2)
    elif discriminant == 0:
        # One real root (repeated)
        x = -b / (2*a)
        return (x,)
    else:
        # No real roots (complex roots)
        return "No real solutions"

print(solve_quadratic_eqn(1, -3, 2))    # Output: (2.0, 1.0)
print(solve_quadratic_eqn(1, -2, 1))    # Output: (1.0,)
print(solve_quadratic_eqn(1, 1, 1))     # Output: No real solutions
print(solve_quadratic_eqn(2, 4, -6))    # Output: (1.0, -3.0)

#Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list.
def print_list(items):
    for item in items:
        print(item)

my_list = ['apple', 'banana', 'cherry']
print_list(my_list)

#Declare a function named reverse_list. It takes an array as a parameter and it returns the reverse of the array (use loops).
def reverse_list(arr):
    reversed_arr = []
    for i in range(len(arr)-1,-1,-1):
        reversed_arr.append(arr[i])
    return reversed_arr

print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(["A", "B", "C"]))

#Declare a function named capitalize_list_items. It takes a list as a parameter and it returns a capitalized list of items


#Declare a function named add_item. It takes a list and an item parameters. It returns a list with the item added at the end.
def add_item(lst,item):
    lst.append(item)
    return lst

food_staff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(add_item(food_staff, 'Meat'))

numbers = [2, 3, 7, 9]
print(add_item(numbers, 5))


#Declare a function named remove_item. It takes a list and an item parameters. It returns a list with the item removed from it.
def remove_item(lst, item):
    return [x for x in lst if x != item]

food_staff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_staff, 'Mango'))

numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3)) 

#Declare a function named sum_of_numbers. It takes a number parameter and it adds all the numbers in that range.
def sum_of_numbers(num):
    sum = 0
    for i in range(num+1):
        sum += i 
    return sum

print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))

#Declare a function named sum_of_odds. It takes a number parameter and it adds all the odd numbers in that range.
def sum_of_odds(num):
    total = 0
    for i in range(1,num+1,2):
        total += i
    return total

print(sum_of_odds(100))

#Declare a function named sum_of_even. It takes a number parameter and it adds all the even numbers in that - range.
def sum_of_even(num):
    total = 0
    for i in range(0,num+1,2):
        total += i
    return total

print(sum_of_even(100))
