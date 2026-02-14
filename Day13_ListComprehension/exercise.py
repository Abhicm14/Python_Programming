#Filter only negative and zero in the list using list comprehension
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

negative_numbers = [i for i in numbers if i <= 0]
print(negative_numbers)

#Flatten the following list of lists of lists to a one dimensional list :
list_of_lists =[[[1, 2, 3]], [[4, 5, 6]], [[7, 8, 9]]]
lst = [number for row in list_of_lists for number in row]
print(lst) #[1, 2, 3, 4, 5, 6, 7, 8, 9]

#Using list comprehension create the following list of tuples:
lst = [(i, i**0, i**1, i**2, i**3, i**4, i**5) for i in range(11)]
print(lst)

#Flatten the following list to a new list:
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
output = [[country.upper(), country[:3].upper(), city.upper()] for [(country, city)] in countries]
print(output)

#Change the following list to a list of dictionaries:
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
output = [{'country': country.upper(), 'city': city.upper()} for [(country, city)] in countries]

print(output)

#Change the following list of lists to a list of concatenated strings:
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
output = [f"{first} {last}" for [(first, last)] in names]

print(output)

#Write a lambda function which can solve a slope or y-intercept of linear functions.
# Slope calculator: (x1, y1, x2, y2)
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1) if x2 != x1 else None

# Y-intercept calculator: (m, x, y)
y_intercept = lambda m, x, y: y - m * x

# Examples
m = slope(2, 4, 6, 12)            # Output: Slope = 2.0
b = y_intercept(m, 2, 4)         # Output: y-intercept = 0.0

print("Slope:", m)
print("Y-Intercept:", b)