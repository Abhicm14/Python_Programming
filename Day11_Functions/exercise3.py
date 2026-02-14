#Write a function called is_prime, which checks if a number is prime.
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3,int(n**0.5)+1,2):
        if n % i == 0:
            return False
    return True

print(is_prime(7))
print(is_prime(10))  
print(is_prime(1))    
print(is_prime(2)) 

#Write a functions which checks if all items are unique in the list.
def are_items_unique(lst):
    return len(lst) == len(set(lst))

print()
print(are_items_unique([1, 2, 3, 4]))      
print(are_items_unique([1, 2, 2, 3]))      
print(are_items_unique(['a', 'b', 'c'])) 

#Write a function which checks if all the items of the list are of the same data type.
def are_all_same_type(lst):
    if not lst:
        return True

    first_type = type(lst[0])
    return all(type(item) == first_type for item in lst)

print()
print(are_all_same_type([1, 2, 3, 4]))       
print(are_all_same_type([1, 2, '3', 4]))        
print(are_all_same_type(['a', 'b', 'c']))       
print(are_all_same_type([1, 2.5, 3]))

#Write a function which check if provided variable is a valid python variable
def is_valid_variable(var_name):
    if not isinstance(var_name, str):
        return False
    
    # Check if it's a valid identifier and not a keyword
    import keyword
    return var_name.isidentifier() and not keyword.iskeyword(var_name)

print()
print(is_valid_variable("my_var"))      
print(is_valid_variable("2var"))       
print(is_valid_variable("for"))         
print(is_valid_variable("_private"))    
print(is_valid_variable("my-var")) 

#Go to the data folder and access the countries-data.py file.
from countries_data import countries_data

#Create a function called the most_spoken_languages in the world. It should return 10 or 20 most spoken languages in the world in descending order
def most_spoken_languages(countries, n=10):
    language_count = {}
    
    for country in countries:
        for language in country.get('languages', []):
            language_count[language] = language_count.get(language, 0) + 1
    
    # Sort by count in descending order
    sorted_languages = sorted(language_count.items(), key=lambda x: x[1], reverse=True)
    
    # Return top n languages
    return sorted_languages[:n]

# Example usage:
print()
print(most_spoken_languages(countries_data, 5))
print(most_spoken_languages(countries_data, 3))

#Create a function called the most_populated_countries. It should return 10 or 20 most populated countries in descending order.
def top_populated(countries, n=5):
    sorted_countries = sorted(countries, key=lambda x: x['population'], reverse=True)
    return sorted_countries[:n]

print()
for country in top_populated(countries_data, 3):
    print(f"{country['name']} - {country['population']}")