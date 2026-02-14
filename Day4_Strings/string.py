greeting = 'Hello, World!'  # String could be made using a single or double quote,"Hello, World!"
print(greeting)

sentence = "I hope you are enjoying 30 days of Python Challenge"
print(sentence)

multiline_string = '''I am a teacher and enjoy teaching.I didn't find anything as rewarding as empowering people.That is why I created 30 days of python.'''
print(multiline_string)

# Another way of doing the same thing
multiline_string = """I am a teacher and enjoy teaching.I didn't find anything as rewarding as empowering people.That is why I created 30 days of python."""
print(multiline_string)

#String Length
print(len(greeting))        
print(len('Hello, World!'))

#String Concatenation
first_name = "Abhishek"
last_name = 'C M'
space = ' '

full_name = first_name + space + last_name
print(full_name)

#Escape Sequences
#   \n:new line
#   \t:Tab
#   \\:Back Slash
#   \':Single Quote
#   \":Double Quote

print("Escape Sequences Demo:\n\tNew Line: \\n\n\tTab: \\t\n\tBack Slash: \\\n\tSingle Quote: \'\n\tDouble Quote: \"")

#String Formatting
#Old Style String Formatting
'''
        %s - String (or any object with a string representation, like numbers)
        %d - Integers
        %f - Floating point numbers
        "%.number of digitsf" - Floating point numbers with fixed precision
'''
#Strings Only
first_name = 'Abhishek'
last_name = 'C M'
language = 'C Programming'

formated_string = 'I am %s %s. I teach %s' %(first_name,last_name,language)
print(formated_string)

#Strings and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of circle with a radius %d is %.2f.'%(radius,area)
print(formated_string)

#NewStyle String Formating(str.format)
first_name = "Abhishek"
last_name = "C M"
language = 'Python'

formated_string = 'I am {} {}. I teach {}'.format(first_name,last_name,language)
print(formated_string)

a = 4
b = 3

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b)) # limits it to two digits after decimal
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))

# Strings  and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of a circle with a radius {} is {:.2f}.'.format(radius, area) # 2 digits after decimal
print(formated_string)

#String Interpolation/f-Strings
a = 4
b = 3
print(f'{a} + {b} = {a +b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')

#Accessing Characters in Strings by Index
language = 'Python'

first_letter = language[0]
print(first_letter) #P

second_letter = language[1]
print(second_letter) #y

last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter) #n

last_letter = language[-1] #negative indexing
print(last_letter) #n

second_last = language[-2]
print(second_last) #o

#Slicing Python Strings
language = 'Python'

first_three = language[0:3] # starts at zero index and up to 3 but not include 3
print(first_three) #Pyt

last_three = language[3:6]
print(last_three)

last_three = language[-3:] #Another Way
print(last_three)

last_three = language[3:] #Another Way
print(last_three)

#Reversing a String
greeting = 'Hello , World!'
print(greeting[::-1])  # !dlroW ,olleH

#Skipping Characetrs While Slicing
language = 'Python'
pto = language[0:6:2] #[start:stop:stepsize]
print(pto)
