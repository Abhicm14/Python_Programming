#Exercises: Level 3
#Call your function shuffle_list, it takes a list as a parameter and it returns a shuffled list
import random

def shuffle_list(lst):
    shuffled = lst.copy()  # Create a copy to avoid modifying the original
    random.shuffle(shuffled)
    return shuffled

# Example usage:
my_list = [1, 2, 3, 4, 5]
print(my_list) 
print(shuffle_list(my_list))

#Write a function which returns an array of seven random numbers in a range of 0-9. All the numbers must be unique.
import random

def seven_unique_random_numbers():
    numbers = []
    while len(numbers) < 7:
        num = random.randint(0, 9)
        if num not in numbers:
            numbers.append(num)
    return numbers

print(seven_unique_random_numbers())

