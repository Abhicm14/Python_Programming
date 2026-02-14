#while loop
''' syntax
        while condition:
            statement
'''

count = 0
while count < 5:
    print(count)
    count = count + 1

'''
  # syntax
        while condition:
            code goes here
        else:
            code goes here
'''
print()
count = 0
while count < 5:
    print(count)
    count = count + 1
else:
    print(count)

#Break
print()
count = 0
while count < 5:
    print(count)
    count = count + 1
    if count == 3:
        break

#Continue
print()
count = 0
while count < 5:
    if count == 3:
        count = count + 1
        continue
    print(count)
    count = count + 1