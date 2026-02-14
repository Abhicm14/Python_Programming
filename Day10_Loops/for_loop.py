#for loop with list
'''
# syntax
    for iterator in lst:
        code goes here
'''
numbers = [0,1,2,3,4,5]
for number in numbers:
    print(number)

#for loop with string
'''
# syntax
    for iterator in string:
        code goes here
'''
print()
language = 'Python'
for letter in language:
    print(letter)

print()
for i in range(len(language)):
    print(language[i])

#for loop with tuple
'''
# syntax
    for iterator in tpl:
        code goes here
'''
print()
numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)

#for loop with dictionary
'''
  # syntax
    for iterator in dct:
        code goes here
'''
print()
person = {
    'first_name':'Abhishek',
    'last_name':'C M',
    'age':23,
    'country':'India',
    'state':'Karnataka',
    'is_married':False,
    'skills':['C Programming', 'Python', 'Shell Scripting', 'STM32', 'ESP32'],
    'address':{'street':'Kote street','zipcode':'583115'},
}
for key in person:
    print(key)

print()
for key, value in person.items():
    print(key, value)

#loops in set
'''
# syntax
    for iterator in st:
        code goes here
'''
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
for company in it_companies:
    print(company)

#Break
print()
numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        break

#Continue
print()
numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        continue
    print('Next number should be ', number + 1) if number != 5 else print("loop's end") 

#Range Function :range(start, end, step)
lst = list(range(11)) 
print(lst)

st = set(range(1, 11))    
print(st) 

lst = list(range(0,11,2))
print(lst)

st = set(range(0,11,2))
print(st) 

# syntax : for iterator in range(start, end, step)
print()
for number in range(0,10,2):
    print(number)

#Nested for loop
'''
# syntax
for x in y:
    for t in x:
        print(t)
'''
print()
for key in person:
    if key == 'skills':
        for skill in person['skills']:
            print(skill)

#for else
'''
# syntax
for iterator in range(start, end, step):
    do something
else:
    print('The loop ended')
'''
print()
for number in range(11):
    print(number)   # prints 0 to 10, not including 11
else:
    print('The loop stops at', number)

#Pass
for number in range(6):
    pass