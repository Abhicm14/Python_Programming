#Day9 : Conditional Statements

#if Condition
#syntax
    #if condition:
        #statement
a = 3
if a > 0:
    print(f'{a} is a positive number')

#if else Condition
#syntax
    #if condition:
        #statement
    #else:
        #statement
a = 3
if a < 0:
    print(f'{a} is a negative number')
else:
    print(f'{a} is a positive number')

#if elif else Condition
#syntax
    #if condition:
        #statement
    #elif condition:
        #statement
    #else:
        #statement
a = 0
if a > 0:
    print(f'{a} is a positive number')
elif a < 0:
    print(f'{a} is a negative number')
else:
    print(f'{a} is a Zero')

#Short 
#syntax : code if condition else code
a = 3
print('A is positive') if a > 0 else print('A is Negative') 


#Nested Conditions
a = 5
if a > 0:
    if a % 2 == 0:
        print('A is a positive and even integer')
    else:
        print('A is a positive and odd number')
elif a == 0:
    print('A is zero')
else:
    print('A is a negative number')


#if condition and Logical operators
#syntax
    #if condition and condition:
        #statement
a = 0
if a > 0 and a % 2 == 0:
        print('A is an even and positive integer')
elif a > 0 and a % 2 !=  0:
     print('A is a positive integer')
elif a == 0:
    print('A is zero')
else:
    print('A is negative')

#if and Or Logical Operators
#sytanx
    #if condition or condition:
        #statement
user = 'James'
access_level = 3
if user == 'admin' or access_level >= 4:
    print('Access granted!')
else:
    print('Access denied!')
