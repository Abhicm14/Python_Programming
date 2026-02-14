#Packing and Unpacking Arguments in python
'''
    we use two operators:
        * for tuples
        ** for dictionaries
'''

#Unpacking 
def sum_of_five_nums(a, b, c, d, e):
    return a + b + c + d + e

lst = [1, 2, 3, 4, 5]
print(sum_of_five_nums(*lst))  # 15

numbers = range(2,7) #Normal Method
print(list(numbers))

args = [2,7]
numbers = range(*args) #Through unpacking
print(numbers)

countries = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']
fin, sw, nor, *rest = countries
print(fin, sw, nor, rest) 

numbers = [1, 2, 3, 4, 5, 6, 7]
one, *middle, last = numbers
print(one, middle, last)

def unpacking_person_info(name, country, city, age):
    return f'{name} lives in {country}, {city}. He is {age} year old.'

dct = {'name':'Abhishek', 'country':'India', 'city':'Bengaluru', 'age':23}
print(unpacking_person_info(**dct))

#Packing

def sum_all(*args):
    s = 0
    for i in args:
        s += i
    return s

print(sum_all(1, 2, 3))
print(sum_all(1, 2, 3, 4, 5, 6, 7))

def packing_person_info(**kwargs):
    for key in kwargs:
        print(f"{key} = {kwargs[key]}")
    return kwargs

print(packing_person_info(name="Abhishek",country="India", city="Bengaluru", age=23))

#Spreading in Python
lst_one = [1,2,3,4,5]
lst_two = [6,7,8,9]
digits_lst = [0,*lst_one,*lst_two]

print(digits_lst)

#Enumerate
for index,item in enumerate([20,30,40]):
    print(index,item)

#Zip
fruits = ['banana', 'orange', 'mango', 'lemon', 'lime']                    
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']
fruits_and_veges = []
for f, v in zip(fruits, vegetables):
    fruits_and_veges.append({'fruit':f, 'veg':v})

print(fruits_and_veges)