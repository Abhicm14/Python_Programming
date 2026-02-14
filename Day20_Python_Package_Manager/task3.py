import requests
from collections import Counter
import statistics

def analyze_countries_data():
   
    print("=" * 80)
    print("Countries Analysis")
    print("=" * 80)
    
    url = 'https://restcountries.com/v3.1/all'
    
    try:
        # Fetch countries data
        response = requests.get(url)
        response.raise_for_status()
        countries_data = response.json()
        
        print(f"\nTotal number of countries: {len(countries_data)}\n")
        
        # ============= 10 LARGEST COUNTRIES BY AREA =============
        countries_with_area = []
        for country in countries_data:
            if 'area' in country and country['area']:
                name = country.get('name', {}).get('common', 'Unknown')
                area = country['area']
                countries_with_area.append({'name': name, 'area': area})
        
        # Sort by area descending
        countries_with_area.sort(key=lambda x: x['area'], reverse=True)
        top_10_largest = countries_with_area[:10]
        
        print("=" * 70)
        print("10 LARGEST COUNTRIES BY AREA")
        print("=" * 70)
        print(f"{'Rank':<6} {'Country':<30} {'Area (km²)':<20}")
        print("-" * 70)
        for i, country in enumerate(top_10_largest, 1):
            print(f"{i:<6} {country['name']:<30} {country['area']:>20,.0f}")
        
        # ============= MOST SPOKEN LANGUAGES =============
        language_counts = Counter()
        all_languages = set()
        
        for country in countries_data:
            if 'languages' in country and country['languages']:
                langs = country['languages'].values()
                for lang in langs:
                    language_counts[lang] += 1
                    all_languages.add(lang)
        
        top_10_languages = language_counts.most_common(10)
        
        print("\n" + "=" * 70)
        print("10 MOST SPOKEN LANGUAGES (by number of countries)")
        print("=" * 70)
        print(f"{'Rank':<6} {'Language':<30} {'Number of Countries':<20}")
        print("-" * 70)
        for i, (language, count) in enumerate(top_10_languages, 1):
            print(f"{i:<6} {language:<30} {count:<20}")
        
        # ============= TOTAL NUMBER OF LANGUAGES =============
        print("\n" + "=" * 70)
        print("TOTAL NUMBER OF UNIQUE LANGUAGES")
        print("=" * 70)
        print(f"Total Languages in Countries API: {len(all_languages)}")
        
        return countries_data
        
    except Exception as e:
        print(f"Error: {e}")
        return None


if __name__ == "__main__":
    analyze_countries_data()