#Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years.
age = int(input("Enter your age : "))
if age >= 18:
    print("You are old enough to drive.")
else:
    print("You need %d more years to learn to drive."%(18 - age))

#Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, and a custom text if my_age = your_age.
your_age = int(input("Enter your age : ")) 
my_age = 23
difference = abs(your_age - my_age)

if your_age > my_age:
    if difference == 1:
        print("You are 1 year older than me.")
    else:
        print(f"You are {difference} years older than me.")
elif your_age < my_age:
    if difference == 1:
        print("I am 1 year older than you.")
    else:
        print(f"I am {difference} years older than you.")
else:
    print("We are the same age!")

#Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, if a is less b return a is smaller than b, else a is equal to b.
number1 = int(input("Enter first number : "))
number2 = int(input("Enter second number : "))

if number1 > number2:
    print(f'{number1} is greater than {number2}')
elif number1 < number2:
    print(f'{number1} is smaller than {number2}')
else:
    print(f'{number1} is equal to {number2}')