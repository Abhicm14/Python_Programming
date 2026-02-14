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

#Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
if 'skills' in person:
    skills_list = person['skills']
    middle_index = len(skills_list) // 2
    if len(skills_list) % 2 == 0:
        print("Middle skills:", skills_list[middle_index - 1], "and", skills_list[middle_index])
    else:
        print("Middle skill:", skills_list[middle_index])
else:
    print("No 'skills' key found in the person dictionary.")


#Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
if 'skills' in person and 'Python' in person['skills']:
    print("The person has Python skill.")
else:
    print("The person does not have Python skill.")

#If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!
skills = person.get('skills',[])

if set(skills) == {'JavaScript', 'React'}:
    print('He is a front end developer')
elif all(skill in skills for skill in ['Node', 'Python', 'MongoDB']):
    print('He is a back end developer')
elif all(skill in skills for skill in ['React', 'Node', 'MongoDB']):
    print('He is a fullstack developer')
else:
    print('Unknown title')

#If the person is married and if he lives in Finland, print the information in the following format:
if person.get('is_married') and person.get('country') == 'India':
    print(f"{person['name']} lives in {person['country']}. He is married.")
