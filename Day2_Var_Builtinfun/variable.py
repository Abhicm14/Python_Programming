#Day2: 30 Days of python programming'

# Variables in Python

first_name = 'Abhishek'
last_name = 'C.M'
country = 'India'
city = 'Bellary'
age = 23
is_married = False
skills = ['C Programming','Shell Scripting','STM32'] #List
person_info = {
	'firstname':'Abhishek',
	'lastname':'C.M',
	'Country':'India',
	'City':'Bellary'
	}	#Dictinoray

#Printing the values stored in the variables

print('First name:',first_name)
print('First name length:',len(first_name))
print('Last name:',last_name)
print('Last name length:',len(last_name))
print('Country:',country)
print('City:',city)
print('Age:',age)
print('Married:',is_married)
print('Skills:',skills)
print('Person information:',person_info)

#Declaring multiple variables in one line

first_name,last_name,country,age,is_married = 'Abhishek','C.M','India',23,False

print(first_name,last_name,country,age,is_married)
print('First name:',first_name)
print('Last name:',last_name)
print('Country:',country)
print('Age:',age)
print('Married:',is_married)
