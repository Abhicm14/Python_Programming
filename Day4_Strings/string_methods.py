#String Methods
    #capitalize(): Converts the first character of the string to capital letter
    #count(): returns occurrences of substring in string, count(substring, start=.., end=..). The start is a starting indexing for counting and end is the last index to count.
    #endswith(): Checks if a string ends with a specified ending
    #expandtabs(): Replaces tab character with spaces, default tab size is 8. It takes tab size argument.
    #find(): Returns the index of the first occurrence of a substring, if not found returns -1
    #rfind(): Returns the index of the last occurrence of a substring, if not found returns -1
    #format(): formats string into a nicer output
    #index(): Returns the lowest index of a substring, additional arguments indicate starting and ending index (default 0 and string length - 1). If the substring is not found it raises a valueError
    #rindex(): Returns the highest index of a substring, additional arguments indicate starting and ending index (default 0 and string length - 1)
    #isalnum(): Checks alphanumeric character
    #isalpha(): Checks if all string elements are alphabet characters (a-z and A-Z)
    #isdecimal(): Checks if all characters in a string are decimal (0-9)
    #isdigit(): Checks if all characters in a string are numbers (0-9 and some other unicode characters for numbers)
    #isnumeric(): Checks if all characters in a string are numbers or number related (just like isdigit(), just accepts more symbols, like ½)
    #isidentifier(): Checks for a valid identifier - it checks if a string is a valid variable name
    #islower(): Checks if all alphabet characters in the string are lowercase
    #isupper(): Checks if all alphabet characters in the string are uppercase
    #join(): Returns a concatenated string
    #strip(): Removes all given characters starting from the beginning and end of the string
    #replace(): Replaces substring with a given string
    #split(): Splits the string, using given string or space as a separator
    #title(): Returns a title cased string
    #swapcase(): Converts all uppercase characters to lowercase and all lowercase characters to uppercase characters
    #startswith(): Checks if String Starts with the Specified String

#capitalize()
challenge = 'thirty days of python'
print(challenge.capitalize())

#count()
print(challenge.count('y'))
print(challenge.count('y',7,14))
print(challenge.count('th'))

#endswith()
print(challenge.endswith('on'))
print(challenge.endswith('tion'))

#expandtabs()
challenge = 'thirty\tdays\tof\tpython'
print(challenge.expandtabs())
print(challenge.expandtabs(10))

#find()
challenge = 'thirty days of python'
print(challenge.find('y'))
print(challenge.find('th'))
print(challenge.find('yp'))

#rfind
print(challenge.rfind('y'))
print(challenge.rfind('th'))

#format()
first_name = "Abhishek"
last_name = "C M"
language = 'Python'

formated_string = 'I am {} {}. I teach {}'.format(first_name,last_name,language)
print(formated_string)

#index()
challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.index(sub_string))
#print(challenge.index(sub_string,9)) #error

#rindex()
sub_string = 'da'
print(challenge.rindex(sub_string))
#print(challenge.rindex(sub_string,9)) #error
print(challenge.rindex('on',8))

#isalnum()
challenge = 'ThirtyDaysPython'
print(challenge.isalnum()) # True

challenge = '30DaysPython'
print(challenge.isalnum()) # True

challenge = 'thirty days of python'
print(challenge.isalnum()) # False, space is not an alphanumeric character

challenge = 'thirty days of python 2019'
print(challenge.isalnum()) # False

#isalpha()
challenge = 'thirty days of python'
print(challenge.isalpha()) # False, space is once again excluded
challenge = 'ThirtyDaysPython'
print(challenge.isalpha()) # True
num = '123'
print(num.isalpha())      # False

#isdecimal()
challenge = 'thirty days of python'
print(challenge.isdecimal())  # False
challenge = '123'
print(challenge.isdecimal())  # True
challenge = '\u00B2'
print(challenge.isdigit())   # False
challenge = '12 3'
print(challenge.isdecimal())  # False, space not allowed

#isdigit()
challenge = 'Thirty'
print(challenge.isdigit()) # False
challenge = '30'
print(challenge.isdigit())   # True
challenge = '\u00B2'
print(challenge.isdigit())   # True

#isnumeric()
num = '10'
print(num.isnumeric()) # True
num = '\u00BD' # ½
print(num.isnumeric()) # True
num = '10.5'
print(num.isnumeric()) # False

#isidentifier()
challenge = '30DaysOfPython'
print(challenge.isidentifier()) # False, because it starts with a number
challenge = 'thirty_days_of_python'
print(challenge.isidentifier()) # True

#islower()
challenge = 'thirty days of python'
print(challenge.islower()) # True
challenge = 'Thirty days of python'
print(challenge.islower()) # False

#isupper()
challenge = 'thirty days of python'
print(challenge.isupper()) #  False
challenge = 'THIRTY DAYS OF PYTHON'
print(challenge.isupper()) # True

#join()
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = ' '.join(web_tech)
print(result) # 'HTML CSS JavaScript React'

web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = '# '.join(web_tech)
print(result) # 'HTML# CSS# JavaScript# React'

#strip()
challenge = 'thirty days of pythoonnn'
print(challenge.strip('noth')) # 'irty days of py'

#replace()
challenge = 'thirty days of python'
print(challenge.replace('python', 'coding')) # 'thirty days of coding'

#split()
challenge = 'thirty days of python'
print(challenge.split()) # ['thirty', 'days', 'of', 'python']
challenge = 'thirty, days, of, python'
print(challenge.split(', ')) # ['thirty', 'days', 'of', 'python']

#title()
challenge = 'thirty days of python'
print(challenge.title()) # Thirty Days Of Python

#swapcase()
challenge = 'thirty days of python'
print(challenge.swapcase())   # THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # tHIRTY dAYS oF pYTHON

#startswith
challenge = 'thirty days of python'
print(challenge.startswith('thirty')) # True

challenge = '30 days of python'
print(challenge.startswith('thirty')) # False
