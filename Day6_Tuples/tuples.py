#Day6 Tuples -are Ordered and Unchangeable(immutable)

#Creating Tuple
empty_tuple = () #syntax
empty_tuple = tuple() #using tuple constructor

#tuple with initial values
fruits = ('banana','orange','mango','lemon')
print(fruits)

#tuple length
no_of_fruits = len(fruits)
print(no_of_fruits)

#positive Indexing
first_fruit = fruits[0]
second_fruit = fruits[1]
print(first_fruit)
print(second_fruit)

#Negative Indexing
last_fruit = fruits[-1]
last_second = fruits[-2]
print(last_second)
print(last_fruit)

#Slicing Tuples
all_fruits = fruits[:]
all_fruits = fruits[0:]
all_fruits = fruits[0:4]
print(all_fruits)

orange_mango = fruits[1:3]
print(orange_mango)
orange_tothe_rest = fruits[1:]
print(orange_tothe_rest)

all_fruits = fruits[-4:]
orange_mango = fruits[-3:-1]
orange_tothe_rest = fruits[-3:]
print(all_fruits)
print(orange_mango)
print(orange_tothe_rest)

#changing tuples to lists
fruits = list(fruits) #tuple to list
print(fruits)
fruits[0] = 'apple'
print(fruits)
fruits = tuple(fruits) #list to tuple
print(fruits)

#Checking Item in tuple
print('orange' in fruits)
print('banana' in fruits)

#joining tuples
fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage','Onion', 'Carrot')
fruits_and_vegetables = fruits + vegetables
print(fruits_and_vegetables)

#Deleting Tuples
del fruits
