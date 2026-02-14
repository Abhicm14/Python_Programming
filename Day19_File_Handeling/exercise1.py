#Write a function which count number of lines and number of words in a text. All the files are in the files the folder
def count_lines_and_words(filename: str):
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()
    lines = text.splitlines()
    # simple tokenization by whitespace
    words = text.split()
    return len(lines), len(words)


# Examples:
print("obama_speech.txt:", count_lines_and_words('./files/obama_speech.txt'))
print("michelle_obama_speech.txt:", count_lines_and_words('./files/michelle_obama_speech.txt'))
print("donald_speech.txt:", count_lines_and_words('./files/donald_speech.txt'))
print("melina_trump_speech.txt:", count_lines_and_words('./files/melina_trump_speech.txt'))

#Read the countries_data.json data file in files directory, create a function that finds the ten most spoken languages
import json
from collections import Counter

def most_spoken_languages(filename: str, n: int = 10):
    with open(filename, 'r', encoding='utf-8') as f:
        countries = json.load(f)

    lang_counter = Counter()
    for country in countries:
        # assuming country['languages'] is a list of strings
        for lang in country.get('languages', []):
            lang_counter[lang] += 1

    # Counter.most_common already returns list of (lang, count)
    # We want (count, lang) tuples
    most_common = lang_counter.most_common()
    result = [(count, lang) for lang, count in most_common[:n]]
    return result

print(most_spoken_languages(filename='./files/countries_data.json', n=10))
print(most_spoken_languages(filename='./files/countries_data.json', n=3))

#Read the countries_data.json data file in files directory, create a function that creates a list of the ten most populated countries
def most_populated_countries(filename: str, n: int = 10):
    with open(filename, 'r', encoding='utf-8') as f:
        countries = json.load(f)

    # Each item: {'name': 'CountryName', 'population': some_number, ...}
    sorted_countries = sorted(
        countries,
        key=lambda c: c.get('population', 0),
        reverse=True
    )

    top_n = sorted_countries[:n]
    result = [
        {'country': c.get('name'), 'population': c.get('population')}
        for c in top_n
    ]
    return result


print(most_populated_countries(filename='./files/countries_data.json', n=10))
print(most_populated_countries(filename='./files/countries_data.json', n=3))




