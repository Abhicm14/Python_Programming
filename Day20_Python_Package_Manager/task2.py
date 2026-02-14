import requests
from collections import Counter
import statistics

def analyze_cats_data():
    
    print("=" * 80)
    print("Cat Breeds Analysis")
    print("=" * 80)
    
    url = 'https://api.thecatapi.com/v1/breeds'
    
    try:
        # Fetch cat breeds data
        response = requests.get(url)
        response.raise_for_status()
        cats_data = response.json()
        
        print(f"\nTotal number of cat breeds: {len(cats_data)}\n")
        
        # ============= WEIGHT ANALYSIS =============
        weights = []
        for cat in cats_data:
            if 'weight' in cat and 'metric' in cat['weight']:
                weight_range = cat['weight']['metric']
                # Parse "3 - 6" format
                parts = weight_range.split('-')
                if len(parts) == 2:
                    try:
                        min_w = float(parts[0].strip())
                        max_w = float(parts[1].strip())
                        midpoint = (min_w + max_w) / 2
                        weights.append({'min': min_w, 'max': max_w, 'mid': midpoint})
                    except ValueError:
                        continue
        
        # Calculate weight statistics
        if weights:
            weight_mids = [w['mid'] for w in weights]
            all_mins = [w['min'] for w in weights]
            all_maxs = [w['max'] for w in weights]
            
            print("=" * 60)
            print("WEIGHT STATISTICS (Metric - kg)")
            print("=" * 60)
            print(f"Overall Minimum:       {min(all_mins):.2f} kg")
            print(f"Overall Maximum:       {max(all_maxs):.2f} kg")
            print(f"Mean (of midpoints):   {statistics.mean(weight_mids):.2f} kg")
            print(f"Median (of midpoints): {statistics.median(weight_mids):.2f} kg")
            print(f"Std Dev (of midpoints):{statistics.stdev(weight_mids):.2f} kg")
        
        # ============= LIFESPAN ANALYSIS =============
        lifespans = []
        for cat in cats_data:
            if 'life_span' in cat:
                lifespan_range = cat['life_span']
                # Parse "12 - 15" format
                parts = lifespan_range.split('-')
                if len(parts) == 2:
                    try:
                        min_l = float(parts[0].strip())
                        max_l = float(parts[1].strip())
                        midpoint = (min_l + max_l) / 2
                        lifespans.append({'min': min_l, 'max': max_l, 'mid': midpoint})
                    except ValueError:
                        continue
        
        # Calculate lifespan statistics
        if lifespans:
            lifespan_mids = [l['mid'] for l in lifespans]
            all_mins_l = [l['min'] for l in lifespans]
            all_maxs_l = [l['max'] for l in lifespans]
            
            print("\n" + "=" * 60)
            print("LIFESPAN STATISTICS (Years)")
            print("=" * 60)
            print(f"Overall Minimum:       {min(all_mins_l):.2f} years")
            print(f"Overall Maximum:       {max(all_maxs_l):.2f} years")
            print(f"Mean (of midpoints):   {statistics.mean(lifespan_mids):.2f} years")
            print(f"Median (of midpoints): {statistics.median(lifespan_mids):.2f} years")
            print(f"Std Dev (of midpoints):{statistics.stdev(lifespan_mids):.2f} years")
        
        # ============= FREQUENCY TABLE OF COUNTRIES =============
        country_counts = Counter()
        for cat in cats_data:
            if 'origin' in cat:
                country_counts[cat['origin']] += 1
        
        print("\n" + "=" * 60)
        print("FREQUENCY TABLE: Country of Origin and Number of Breeds")
        print("=" * 60)
        print(f"{'Country':<30} {'Number of Breeds':<20}")
        print("-" * 60)
        for country, count in country_counts.most_common():
            print(f"{country:<30} {count:<20}")
        
        print(f"\nTotal countries represented: {len(country_counts)}")
        
        return cats_data
        
    except Exception as e:
        print(f"Error: {e}")
        return None


if __name__ == "__main__":
    analyze_cats_data()