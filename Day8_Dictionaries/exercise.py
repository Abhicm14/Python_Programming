#Create an empty dictionary called dog
dog = {}

#Add name, color, breed, legs, age to the dog dictionary
dog['name'] = 'chintu'
dog['color'] = 'white'
dog['breed'] = 'german shepherd'
dog['legs'] = 4
dog['age'] = 12
print(dog)

#Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary
student_dictionary = {'first_name':'Abhishek','last_name':'C M','gender':'Male','age':23,'marital_status':'Single','skills':['C Programming', 'Python', 'Shell Scripting', 'STM32', 'ESP32'],'address':{'street':'Kote street','zipcode':'583115'}}

#Get the length of the student dictionary
print(len(student_dictionary))

#Get the value of skills and check the data type, it should be a list
print(student_dictionary['skills'])
print(type(student_dictionary['skills']))

#Modify the skills values by adding one or two skills
student_dictionary['skills'].append('git')
student_dictionary['skills'].append('Ubuntu')
print(student_dictionary['skills'])

#Get the dictionary keys as a list
dct_keys = student_dictionary.keys()
print(dct_keys)

#Get the dictionary values as a list
dct_values = student_dictionary.values()
print(dct_values)

#Change the dictionary to a list of tuples using items() method
student_list = student_dictionary.items()
print()
print(student_list)

#Delete one of the items in the dictionary
print()
print(student_dictionary.pop('marital_status'))
print(student_dictionary.popitem())

#Delete one of the dictionaries
del dog