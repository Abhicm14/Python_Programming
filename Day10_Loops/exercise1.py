#Iterate 0 to 10 using for loop, do the same using while loop.
for i in range(11):
    print(i,end=' ')

print()
count = 0
while count < 11:
    print(count,end=' ')
    count  = count + 1

#Iterate 10 to 0 using for loop, do the same using while loop.
print()
for i in range(10, -1, -1):
    print(i, end=' ')

print()
count = 10
while count > -1:
    print(count,end=' ')
    count  = count - 1

#Write a loop that makes seven calls to print(), so we get on the output the following triangle:
print()
for i in range(8):
    for j in range(i):
        print('#', end=' ')
    print()

#Use nested loops to create the following:
print()
for i in range(8):
    for j in range(8):
        print('#', end=' ')
    print() 

#Print the following pattern:
print()
for i in range(11):
    print(f'{i} x {i} = {i*i}')

#Iterate through the list, ['Python', 'Numpy','Pandas','Django', 'Flask'] using a for loop and print out the items.
skills = ['Python', 'Numpy','Pandas','Django', 'Flask']
print()
for skill in skills:
    print(skill,end=' ')


#Use for loop to iterate from 0 to 100 and print only even numbers
print()
for even in range(0 ,101,2):
    print(even,end=' ')

#Use for loop to iterate from 0 to 100 and print only odd numbers
print()
for odd in range(1, 101, 2):
    print(odd, end=' ')
