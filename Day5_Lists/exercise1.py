#Declare an empty list
family = []

#Declare a list with more than 5 items
family = ['Father','Mother','Sister','Brother','Daughter']

#Find the length of your list
print(len(family))

#Get the first item, the middle item and the last item of the list
first_one = family[0] 
print(first_one)
middle_one = family[2] 
print(middle_one)
last_one = family[-1] 
print(last_one)

#Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
mixed_data_types = ['Abhishek',23,5.2,'Single','H No 43 Ward No 1 Kote Street Yelubenchi 583115']

#Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
it_companies = ['Facebook','Google','Microsoft','Apple','IBM','Oracle','Amazon']

#Print the list using print()
print(mixed_data_types)
print(it_companies)

#Print the number of companies in the list
print(len(it_companies))

#Print the first, middle and last company
print(it_companies[0])
print(it_companies[3])
print(it_companies[-1])

#Print the list after modifying one of the companies
it_companies[2] = 'Zoho'
print(it_companies)

#Add an IT company to it_companies
it_companies.append('Microsoft')

#Insert an IT company in the middle of the companies list
it_companies.insert(2,'Infosys')
print(it_companies)

#Change one of the it_companies names to uppercase (IBM excluded!)
it_companies[1] = it_companies[1].upper()
print(it_companies)

#Join the it_companies with a string '#;'
it_companies = it_companies + ['#']
print(it_companies)

#Check if a certain company exists in the it_companies list.
does_exist = '#' in it_companies
print(does_exist)
does_exist = '@' in it_companies
print(does_exist)

#Sort the list using sort() method
it_companies.sort()
print(it_companies)

#Reverse the list in descending order using reverse() method
it_companies.sort(reverse=True)
print(it_companies)

#Slice out the first 3 companies from the list
print(it_companies[0:3])

#Slice out the last 3 companies from the list
print(it_companies[7:])

#Slice out the middle IT company or companies from the list
print(it_companies[3:7])

#Remove the first IT company from the list
print(it_companies.pop(0))

#Remove the middle IT company or companies from the list
print(it_companies.pop(5))

#Remove the last IT company from the list
print(it_companies.pop(len(it_companies)-1))

#Remove all IT companies from the list
del it_companies[0:]
print(it_companies)

#Destroy the IT companies list
del it_companies
#print(it_companies)

#Join the following lists:
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
web_techs = front_end + back_end
print(web_techs)

#After joining the lists in question 26. Copy the joined list and assign it to a variable full_stack, then insert Python and SQL after Redux.
full_stack = web_techs.copy()
full_stack.insert(0,'Python')
full_stack.append('Redux')
full_stack.append('SQL')
print(full_stack)