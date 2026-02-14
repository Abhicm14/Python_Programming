from functools import reduce
import string

countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#Use map to create a new list by changing each country to uppercase in the countries list
countries_upper = list(map(str.upper, countries))
print("\nCountries uppercase: ",countries_upper)

#Use map to create a new list by changing each number to its square in the numbers list
numbers_squared = list(map(lambda x: x*x, numbers))
print("Numbers squared:", numbers_squared)

#Use map to change each name to uppercase in the names list
names_upper = list(map(str.upper, names))
print("Names uppercase:", names_upper)

#Use filter to filter out countries containing 'land'.
countries_with_land = list(filter(lambda c: 'land' in c.lower(), countries))
print("Contains 'land':", countries_with_land)

#Use filter to filter out countries having exactly six characters.
six_char_countries = list(filter(lambda c: len(c) == 6, countries))
print("Exactly 6 letters:", six_char_countries)

#Use filter to filter out countries containing six letters and more in the country list.
six_or_more = list(filter(lambda c: len(c) >= 6, countries))
print("6 letters or more:", six_or_more)

#Use filter to filter out countries starting with an 'E'
starts_with_e = list(filter(lambda c: c.startswith('E'), countries))
print("Starts with E:", starts_with_e)

#Chain two or more list iterators (eg. arr.map(callback).filter(callback).reduce(callback))
result = reduce(lambda acc, x: acc + x,
                filter(lambda x: x % 2 == 0,
                       map(lambda x: x**2, numbers)))
print("Chain result (sum of squares of even numbers):", result)

#Declare a function called get_string_lists which takes a list as a parameter and then returns a list containing only string items.
def get_string_lists(lst):
    return [item for item in lst if isinstance(item, str)]

print(get_string_lists([1, 'hi', 3.14, 'hello', True, 'end']))

#Use reduce to sum all the numbers in the numbers list.
total = reduce(lambda x, y: x + y, numbers)
print("Sum of numbers:", total)

#Use reduce to concatenate all the countries and to produce this sentence: Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries
sentence = reduce(lambda x, y: x + ', ' + y, countries[:-1]) + ', and ' + countries[-1] + ' are north European countries'
print(sentence)

#Declare a function called categorize_countries that returns a list of countries with some common pattern (you can find the countries list in this repository as countries.js(eg 'land', 'ia', 'island', 'stan')).
def categorize_countries(countries_list, patterns=['land', 'ia', 'island', 'stan']):
    result = {}
    for pattern in patterns:
        matched = [c for c in countries_list if pattern.lower() in c.lower()]
        if matched:
            result[pattern] = matched
    return result

print(categorize_countries(countries))

#Create a function returning a dictionary, where keys stand for starting letters of countries and values are the number of country names starting with that letter.
def count_by_starting_letter(countries_list):
    counts = {}
    for country in countries_list:
        letter = country[0].upper()
        counts[letter] = counts.get(letter, 0) + 1
    return counts

print(count_by_starting_letter(countries))

#Declare a get_first_ten_countries function - it returns a list of first ten countries from the countries.js list in the data folder.
def get_first_ten_countries(countries_list):
    return countries_list[:10]

#Declare a get_last_ten_countries function that returns the last ten countries in the countries list.
def get_last_ten_countries(countries_list):
    return countries_list[-10:]
