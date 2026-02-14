#File Handling
'''
    # Syntax
        open('filename', mode) # mode(r, a, w, x, t,b) 
        
        "r" - Read - Default value. Opens a file for reading, it returns an error if the file does not exist
        "a" - Append - Opens a file for appending, creates the file if it does not exist
        "w" - Write - Opens a file for writing, creates the file if it does not exist
        "x" - Create - Creates the specified file, returns an error if the file exists
        "t" - Text - Default value. Text mode
        "b" - Binary - Binary mode (e.g. images)
'''

#Opening file for reading
f = open('./data/data.txt') # default read Mode
print(f)

#Read Using Different methods
txt = f.read()
print(type(txt))
print(txt)
f.close()

#Print first 10 Char of file
f = open('./data/data.txt')
txt1 = f.read(10)
print(type(txt1))
print(txt1)
f.close()

#readlines() : read all the text line by line
f = open('./data/data.txt')
lines = f.readlines(10)
print(type(lines))
print(lines)
f.close()

#Another way get lines
f = open('./data/data.txt')
lines = f.read().splitlines()
print(type(lines))
print(lines)
f.close()

#closes the file itself
with open('./data/data.txt') as f:
    lines = f.read().splitlines()
    print(type(lines))
    print(lines)

#Opening Files for Writing and Updating
with open('./data/data.txt','a') as f:
    f.write('I am working as the Embedded Engineer In the Loginware Softtech Pvt Ltd Bengaluru')

with open('./data/writing_file.txt','w') as f:
    f.write('This text will be written in a newly created file') 

#Deleting files
import os
if os.path.exists('./files/example.txt'):
    os.remove('./files/example.txt') #file does not exist, the remove method will raise an error
else:
    print('The file does not exist')