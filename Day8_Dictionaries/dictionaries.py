#Day8 : Dictionaries

#Creating Dictionary
empty_dict = {}
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}# Dictionary with data values

#Example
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

#Dictionary length
print(len(person))

#accessing Dictionary Items
print(person['first_name'])
print(person['country'])
print(person['skills'])
print(person['address']['street'])
#print(person['city']) #Error city does not exist in the dictinoray
print()
#accessing without getting error
print(person.get('first_name'))
print(person.get('country'))
print(person.get('skills'))
print(person.get('city')) #does not get error get none

#adding items to Dictionary
person['job_title'] = 'Embedded Engineer'
person['skills'].append('HTML')
person['address']['wardno'] = '1'
person['city'] = 'Bellary'
print()
print(person)

#modifying dictionary
person['city'] = 'Bengaluru'
person['age'] = '22'
person['first_name'] = 'Amar'
print()
print(person)

#checking Keys in dict
print('city' in person)

#Removing key and value pairs from dict
person.pop('first_name')
person.popitem()
del person['is_married']
print()
print(person)

#changing dictinary to list
print()
print(person.items())

#clearing dictionary
#print(person.clear())

#delete dictionary
#del person

#copy dictionary
person_copy = person.copy()

#getting keys
keys = person.keys()
print(keys)

#getting values
values = person.values()
print(values)