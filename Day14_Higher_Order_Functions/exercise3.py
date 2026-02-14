#Use the countries_data.py file and follow the tasks below:
from countries_data import countries_data

#Sort countries by name, by capital, by population
by_name      = sorted(countries_data, key=lambda c: c['name'])
by_capital   = sorted(countries_data, key=lambda c: c.get('capital', ''))
by_population = sorted(countries_data, key=lambda c: c['population'], reverse=True)

print(f"Most populated: {by_population[0]['name']} ({by_population[0]['population']:,})")
print(f"Least populated: {by_population[-1]['name']} ({by_population[-1]['population']:,})")

#Sort out the ten most spoken languages by location.
from collections import Counter

language_count = Counter()
for country in countries_data:
    if 'languages' in country:
        language_count.update(country['languages'])

most_spoken = language_count.most_common(10)

print("\n=== 10 Most Spoken Languages ===")
for lang, count in most_spoken:
    print(f"{lang}: {count} countries")

#Sort out the ten most populated countries.
most_populated = sorted(countries_data, key=lambda x: x['population'], reverse=True)[:10]

print("\n=== 10 Most Populated Countries ===")
for country in most_populated:
    print(f"{country['name']:25} {country['population']:12,}")
