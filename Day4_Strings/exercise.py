#Day 4 Exercise Problems

#Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
print('Thirty'+' '+'Days'+' '+'Of'+' '+'Python'+'.')

#Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
print('Coding'+' '+'For'+' '+'All'+'.')

#Declare a variable named company and assign it to an initial value "Coding For All".
company = "Coding For All"

#Print the variable company using print().
print(company)

#Print the length of the company string using len() method and print().
print(len(company))

#Change all the characters to uppercase letters using upper() method.
print(company.upper())

#Change all the characters to lowercase letters using lower() method.
print(company.lower())

#Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
print(company.capitalize())
print(company.title())
print(company.swapcase())

#Cut(slice) out the first word of Coding For All string.
print(company[0:6])

#Check if Coding For All string contains a word Coding using the method index, find or other methods.
print(company.find('Coding'))
print(company.index('Coding'))
print(company.startswith('Coding'))
print(company.count('Coding'))

#Replace the word coding in the string 'Coding For All' to Python.
print(company.replace('Coding','Python'))

#Change Python for Everyone to Python for All using the replace method or other methods.
print('Python for Everyone'.replace('Everyone','All'))
parts = 'Python for Everyone'.split()
parts[-1] = 'All'
new = ' '.join(parts)
print(new)

#Split the string 'Coding For All' using space as the separator (split()) 
print(company.split())

#"Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
print("Facebook,Google,Microsoft,Apple,IBM,Oracle,Amazon".split(','))

#What is the character at index 0 in the string Coding For All.
print(company[0])

#What is the last index of the string Coding For All.
print(len(company)-1)

#What character is at index 10 in "Coding For All" string
print(company[10])

#Create an acronym or an abbreviation for the name 'Python For Everyone'.
phrase = 'Python For Everyone'
words = phrase.split()
acronym = words[0][0] + words[1][0] + words[2][0]
print(acronym.upper())

#Create an acronym or an abbreviation for the name 'Coding For All'.
words = company.split()
acronym = words[0][0] + words[1][0] + words[2][0]
print(acronym.upper())

#Use index to determine the position of the first occurrence of C in Coding For All.
print(company.index('C'))

#Use index to determine the position of the first occurrence of F in Coding For All.
print(company.index('F'))

#Use rfind to determine the position of the last occurrence of l in Coding For All People.
print(company.rfind('l'))

#Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
sentence = 'You cannot end a sentence with because because because is a conjunction'
print(sentence.index('because'))
print(sentence.find('because'))

#Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
print(sentence.rfind('because'))

#Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
sentence = 'You cannot end a sentence with because because because is a conjunction'
phrase_to_remove = 'because because because'
print(sentence.replace(phrase_to_remove, '').strip())

#Does ''Coding For All' start with a substring Coding?
print('Coding For All'.startswith('Coding'))

#Does 'Coding For All' end with a substring coding?
print('Coding For All'.endswith('Coding'))

#'   Coding For All      '  , remove the left and right trailing spaces in the given string
print('   Coding For All      '.strip())

#Which one of the following variables return True when we use the method isidentifier():
print('30DaysOfPython'.isidentifier())
print("thirty_days_of_python".isidentifier())

#The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
print('# '.join(['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']))

#Use the new line escape sequence to separate the following sentences.
print("I am enjoying this challenge.\nI just wonder what is next.")

#Use a tab escape sequence to write the following lines.
print("Name\tAge\tCountry\tCity\nAbhi\t23\tIndia\tBellary")

#Use the string formatting method to display the following
radius = 10
area = 3.14 * radius ** 2
print("The area of a circle with radius {} is {} meters square.".format(radius,area))
print("The area of a circle with radius %d is %.2f meters square."%(radius,area))
print(f"The area of a circle with radius {radius} is {area} meters square.")

#Make the following using string formatting methods
a = 8
b = 6

print(f'{a} + {b} = {a+b}')
print(f'{a} - {b} = {a-b}')
print(f'{a} * {b} = {a*b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} // {b} = {a//b}')
print(f'{a} % {b} = {a%b}')
print(f'{a} ** {b} = {a**b}')