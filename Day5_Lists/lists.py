#A list is collection of different data types which is ordered and modifiable(mutable). A list can be empty or it may have different data type items.

#Create a list
    #Using built in function
lst = list() #syntax

empty_list = list()# this is an empty list, no item in the list
print(len(empty_list))

    #using square brackets,[]
lst = [] #syntax
empty_lst = []# this is an empty list, no item in the list
print(len(empty_lst))

#some Initial lists
fruits = ['Banana','Orange','Mango','Lemon']
vegetables = ['Tomato','Potato','Cabbage','Onion','Carrot']
animal_products = ['Milk','Butter','Yoghurt','Egg']
web_techs = ['HTML','CSS','JS','React','Redux','Node','MongDB']
countries = ['Finland','Estonia','Denmark','Sweden','Norway']

print('Fruits : ',fruits)
print('Number of fruits : ',len(fruits))
print('Vegetables:', vegetables)
print('Number of vegetables:', len(vegetables))
print('Animal products:',animal_products)
print('Number of animal products:', len(animal_products))
print('Web technologies:', web_techs)
print('Number of web technologies:', len(web_techs))
print('Countries:', countries)
print('Number of countries:', len(countries))

#Lists can have items of different data types
lst = ['Abhishek', 250, True, {'country':'Finland', 'city':'Helsinki'}] # list containing different data types

#Accessing List Items Using Positive Indexing
first_fruit = fruits[0]
print(first_fruit)

second_fruit = fruits[1]
print(second_fruit)

last_fruit = fruits[len(fruits)-1]
print(last_fruit)

#Accessing List Items Using Negative Indexing
first_fruit = fruits[-4]
last_fruit = fruits[-1]
second_last = fruits[-2]
print(first_fruit)
print(last_fruit)
print(second_last)

#Unpacking List items
lst = ['item1','item2','item3', 'item4', 'item5']
first_item, second_item, third_item, *rest = lst
print(first_item)     # item1
print(second_item)    # item2
print(third_item)     # item3
print(rest)           # ['item4', 'item5']

# First Example
fruits = ['banana', 'orange', 'mango', 'lemon','lime','apple']
first_fruit, second_fruit, third_fruit, *rest = fruits 
print(first_fruit)     # banana
print(second_fruit)    # orange
print(third_fruit)     # mango
print(rest)           # ['lemon','lime','apple']

# Second Example about unpacking list
first, second, third,*rest, tenth = [1,2,3,4,5,6,7,8,9,10]
print(first)          # 1
print(second)         # 2
print(third)          # 3
print(rest)           # [4,5,6,7,8,9]
print(tenth)          # 10

# Third Example about unpacking list
countries = ['Germany', 'France','Belgium','Sweden','Denmark','Finland','Norway','Iceland','Estonia']
gr, fr, bg, sw, *scandic, es = countries
print(gr)
print(fr)
print(bg)
print(sw)
print(scandic)
print(es)

#Slicing Items from a List
    #Positive Indexing
all_fruits = fruits[0:4]
all_fruits = fruits[0:]
orange_and_mango = fruits[1:3]
orange_mango_lemon = fruits[1:]
orange_and_lemon = fruits[::2]
    
    #Negative Indexing
all_fruits = fruits[-4:]
orange_and_mango = fruits[-3:-1]
orange_mango_lemon = fruits[-3:]
reverse_fruits = fruits[::-1] 

#Modifying Lists
print(fruits)
fruits[0] = 'avocado'
fruits[1] = 'apple'
last_index = len(fruits) - 1
fruits[last_index] = 'orange'
print(fruits) 

#Checking Items in a List
does_exist = 'banana' in fruits
print(does_exist)
does_exist = 'lime' in fruits
print(does_exist) 

#Adding Items to a list
lst = list()
lst.append('asdas') # syntax

fruits.append('banana') #adds at end of list
print(fruits)
fruits.append("Pineapple") #adds at end of list
print(fruits)

#Inserting Items into list
fruits.insert(2, 'Watermelon')
print(fruits)       
fruits.insert(3, 'Papaya')
print(fruits)

#Removing Items from a List
fruits.remove('banana')
print(fruits)
fruits.remove('lemon')
print(fruits)

#Removing Items using pop
fruits.pop()
print(fruits)

fruits.pop(0)
print(fruits) 

#Removing Items Using Del
del fruits[0]
print(fruits)
del fruits[1]
print(fruits)
del fruits[1:3]
print(fruits)

#Clearing List
fruits1 = ['banana', 'orange', 'mango', 'lemon']
fruits1.clear()
print(fruits1)

#Copying a List
fruits1 = fruits.copy()
print(fruits1)

#Joining Lists Using (+)
positive_numbers = [1, 2, 3, 4, 5]
zero = [0]
negative_numbers = [-5,-4,-3,-2,-1]
integers = negative_numbers + zero + positive_numbers
print(integers) # [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]

fruits = ['banana', 'orange', 'mango', 'lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
fruits_and_vegetables = fruits + vegetables
print(fruits_and_vegetables)

#Joining Using extend() Method
num1 = [0, 1, 2, 3]
num2= [4, 5, 6]
num1.extend(num2)
print('Numbers:', num1) # Numbers: [0, 1, 2, 3, 4, 5, 6]

negative_numbers = [-5,-4,-3,-2,-1]
positive_numbers = [1, 2, 3,4,5]
zero = [0]
negative_numbers.extend(zero)
negative_numbers.extend(positive_numbers)
print('Integers:', negative_numbers) # Integers: [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]

fruits = ['banana', 'orange', 'mango', 'lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
fruits.extend(vegetables)
print('Fruits and vegetables:', fruits )

#Counting Items in a List
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.count('orange'))   # 1

ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.count(24))           # 3

#Finding Index of an Item
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.index('orange'))   # 1

ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.index(24))           # 2, the first occurrence

#Reversing a List
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.reverse()
print(fruits) # ['lemon', 'mango', 'orange', 'banana']

ages = [22, 19, 24, 25, 26, 24, 25, 24]
ages.reverse()
print(ages) # [24, 25, 24, 26, 25, 24, 19, 22]

#Sorting List Items
'''#syntax
    lst = ['item1', 'item2']
    lst.sort()                # ascending
    lst.sort(reverse=True)    # descending
'''
#sort(): this method modifies the original list
ages = [22, 19, 24, 25, 26, 24, 25, 24]
ages.sort()
print(ages) #  [19, 22, 24, 24, 24, 25, 25, 26]

ages.sort(reverse=True)
print(ages) #  [26, 25, 25, 24, 24, 24, 22, 19]

#sorted(): returns the ordered list without modifying the original list
fruits = ['banana', 'orange', 'mango', 'lemon']
print(sorted(fruits))   # ['banana', 'lemon', 'mango', 'orange']
# Reverse order
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits = sorted(fruits,reverse=True)
print(fruits)     # ['orange', 'mango', 'lemon', 'banana']


