import math

age = 23
height = 5.3
com = 1 + 1j

#Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h).
print()
base = int(input("Enter Base:"))
height = int(input("Enter height:"))
area_of_triangle = 0.5 * base * height
print("The area of the triangle is : ",area_of_triangle)

#Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c).
print()
sideA = int(input("Enter Side A:"))
sideB = int(input("Enter Side B:"))
sideC = int(input("Enter Side C:"))

perimeter_of_triangle = sideA + sideB + sideC

print("The perimeter of the triangle is : ",perimeter_of_triangle)

#Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
print()
length = int(input("Enter Length : "))
width = int(input("Enter width : "))
area_of_rectangle = length * width
perimeter_of_rectangle = 2 * (length+width)
print("The area of Rectangle : ",area_of_rectangle)
print("The Perimeter of Rectangle : ",perimeter_of_rectangle)

#Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.
print()
radius = float(input("Enter radius:"))
area_of_circle = 3.145 * radius * radius
circumference_of_circle = 2 * 3.145 * radius
print("The area of Circle : ",area_of_circle)
print("The Circumference of Circle : ",circumference_of_circle)

#Calculate the slope, x-intercept and y-intercept of y = 2x -2
slope1 = 2
y = -2
x = 1 
print()
print("Slope : ",slope1)
print("X intercept : ",x)
print("Y intercept : ",y)

#Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)
x1,y1=2,2
x2,y2=6,10

diffx = x2-x1
diffy = y2-y1

slope2 = diffy / diffx

square_sum = diffx**2 + diffy**2
distance = math.sqrt(square_sum)

print("Slope of (2,2) and (6,10) : ",slope2)
print("Euclidean Distance b/w (2,2) and (6,10) is:", distance)

#Compare the slopes in tasks 8 and 9.
print(slope1 == slope2)

#Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0
#y = ((x**2)+(6*x)+9)
y = ((0**2)+(6*0)+9) #when x = 0
y = ((1**2)+(6*1)+9) #when x = 1
y = ((-1**2)+(6*-1)+9)#when x = -1
y = ((2**2)+(6*2)+9) #when x = 2
y = ((-2**2)+(6*-2)+9)#when x =-2
y = ((3**2)+(6*3)+9)#when x=3
y = ((-3**2)+(6*-3)+9)#when x=-3
print("For (y = x^2 + 6x + 9) y=0, when x=-3")

#Find the length of 'python' and 'dragon' and make a falsy comparison statement.
print()
print("The Length of 'Python': ",len('python'))
print("The Length of 'dragon':",len('dragon'))

print()
print("Is length of 'python' not equal to length of 'dragon'?", len('python') != len('dragon'))

#Use and operator to check if 'on' is found in both 'python' and 'dragon'
print()
print("'on' in 'python' and 'on' in 'dragon' :" ,'on' in 'python' and 'on' in 'dragon')

#I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
print()
print("'jargon' in 'I hope this course is not full of jargon.' :" ,'jargon' in 'I hope this course is not full of jargon')

#There is no 'on' in both dragon and python
print()
print("'on' not in 'python' and 'dragon'?",'on' not in 'python' and 'on' not in 'dragon')

#Find the length of the text python and convert the value to float and convert it to string
print()
len_python = len('python')
float_len = float(len_python)
str_len = str(float_len)

print(str_len)

#Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
number = 10

print("Even" if 10 % 2 == 0 else "Odd")

#Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
result = 7 // 3 == int(2.7)
print()
print(result)

#Check if type of '10' is equal to type of 10
result = type('10') == type(10)
print()
print(result)

#Check if int('9.8') is equal to 10
#result = int('9.8') == 10 #ValueError: invalid literal for int() with base 10: '9.8'
result = int(float('9.8')) == 10
print()
print(result)

#Writ a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
hours = int(input("Enter Hours :"))
per_hour = int(input("Enter rate per hour : "))
weekly_earn = hours * per_hour
print()
print("Your Weekly Earning is : ",weekly_earn)

#Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years
years = int(input("Enter Numbers of Years you have lived : "))
number_sec = years * 365 * 24 * 60 * 60
print()
print("You Have Lived for ",number_sec,"Seconds")

#Write a Python script that displays the following table
for n in range(1, 6):
    print(n, n**0, n**1, n**2, n**3)