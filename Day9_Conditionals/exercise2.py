#Write a code which gives grade to students according to theirs scores
score = int(input("Enter the score of the student : "))

if score >= 80 and score <= 100:
    print("Student got 'A' Grade")
elif score >= 70 and score <= 79:
    print("Student got 'B' Grade")
elif score >= 60 and score <= 69:
    print("Student got 'C' Grade")
elif score >= 50 and score <= 59:
    print("Student got 'D' Grade")
elif score >= 0 and score <= 49:
    print("Student got 'F' Grade")
else:
    print("Score cannot be negative or cannot be greater than 100")

#Check if the season is Autumn, Winter, Spring or Summer. If the user input is: September, October or November, the season is Autumn. December, January or February, the season is Winter. March, April or May, the season is Spring June, July or August, the season is Summer
month = input("Enter the name of the month: ").strip().lower()

if month in ['september', 'october', 'november']:
    print("The season is Autumn.")
elif month in ['december', 'january', 'february']:
    print("The season is Winter.")
elif month in ['march', 'april', 'may']:
    print("The season is Spring.")
elif month in ['june', 'july', 'august']:
    print("The season is Summer.")
else:
    print("Invalid month entered.")

#If a fruit doesn't exist in the list add the fruit to the list and print the modified list. If the fruit exists print('That fruit already exist in the list')
fruits = ['banana', 'orange', 'mango', 'lemon']

new_fruit = input("Enter the name of a fruit: ").strip().lower()

if new_fruit in fruits:
    print("That fruit already exists in the list.")
else:
    fruits.append(new_fruit)
    print("Fruit added to the list.")
    print("Updated fruit list:", fruits)