#Go to the data folder and use the countries.py file. Loop through the countries and extract all the countries containing the word land.

# ✅ Import the list from countries.py
from countries import countries

# ✅ Find countries containing "land"
land_countries = [country for country in countries if "land" in country.lower()]

print("✅ Countries containing 'land':")
for country in land_countries:
    print("-", country)

#This is a fruit list, ['banana', 'orange', 'mango', 'lemon'] reverse the order using loop.
fruits = ['banana', 'orange', 'mango', 'lemon']
reversed_fruits = []

# Reverse using loop
for i in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[i])

print("Reversed fruits:", reversed_fruits)

#Go to the data folder and use the countries_data.py file.
    
#What are the total number of languages in the data

from countries_data import countries_data

language_set = set()

for country in countries_data:
    for language in country.get('languages',[]):
        language_set.add(language)

print("Total number of unique languages:", len(language_set))

#Find the ten most spoken languages from the data

from collections import Counter
from countries_data import countries_data

language_counter = Counter()

for country in countries_data:
    for language in country.get('languages', []):
        language_counter[language] += 1

most_spoken_languages = language_counter.most_common(10)

print("Top 10 most spoken languages (by number of countries):")
for lang, count in most_spoken_languages:
    print(f"{lang}: {count} countries")

#Find the 10 most populated countries in the world

from countries_data import countries_data

# Sort by population
most_populated_countries = sorted(
    countries_data,
    key=lambda x: x['population'],
    reverse=True
)[:10]

print("Top 10 most populated countries:")
for country in most_populated_countries:
    print(f"{country['name']}: {country['population']}")