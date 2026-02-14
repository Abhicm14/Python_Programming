import requests
from bs4 import BeautifulSoup

def scrape_uci_datasets():
    """
    Scrape UCI Machine Learning Repository
    Extract information about datasets
    """
    print("=" * 80)
    print("UCI Machine Learning Repository - Web Scraping")
    print("=" * 80)
    
    url = 'https://archive.ics.uci.edu/ml/datasets.php'
    
    try:
        # Fetch the webpage
        print(f"\nFetching URL: {url}")
        response = requests.get(url)
        response.raise_for_status()
        
        # Parse with BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')
        
        print(f"Successfully fetched and parsed the page!\n")
        
        # ============= FIND ALL TABLES =============
        tables = soup.find_all('table')
        print("=" * 70)
        print("TABLE ANALYSIS")
        print("=" * 70)
        print(f"Number of tables found on page: {len(tables)}")
        
        # Analyze each table
        for idx, table in enumerate(tables):
            rows = table.find_all('tr')
            print(f"\nTable {idx + 1}: {len(rows)} rows")
        
        # ============= EXTRACT DATASET INFORMATION =============
        datasets = []
        dataset_links = []
        
        # Look for links to datasets
        all_links = soup.find_all('a', href=True)
        
        for link in all_links:
            href = link['href']
            text = link.text.strip()
            
            # Look for dataset-related links
            if 'datasets/' in href.lower() or 'machine-learning-databases' in href.lower():
                if text and len(text) > 2:  # Filter out empty or very short links
                    datasets.append(text)
                    dataset_links.append({'name': text, 'url': href})
        
        # Remove duplicates while preserving order
        seen = set()
        unique_datasets = []
        for dataset in datasets:
            if dataset not in seen:
                seen.add(dataset)
                unique_datasets.append(dataset)
        
        print("\n" + "=" * 70)
        print("DATASETS FOUND")
        print("=" * 70)
        print(f"Total unique datasets/links found: {len(unique_datasets)}")
        
        # ============= COUNT ROWS IN MAIN TABLE =============
        # The main table usually has the most rows
        main_table = None
        max_rows = 0
        
        for table in tables:
            rows = table.find_all('tr')
            if len(rows) > max_rows:
                max_rows = len(rows)
                main_table = table
        
        if main_table:
            print(f"\nLargest table found with {max_rows} rows")
            print("(This likely represents the main datasets listing)")
            
            # Try to extract headers
            headers = []
            header_row = main_table.find('tr')
            if header_row:
                ths = header_row.find_all('th')
                headers = [th.text.strip() for th in ths]
                if headers:
                    print(f"\nTable headers: {', '.join(headers)}")
        
        # ============= DISPLAY SAMPLE DATASETS =============
        if unique_datasets:
            print("\n" + "=" * 70)
            print("SAMPLE OF DATASETS (First 20)")
            print("=" * 70)
            for i, dataset in enumerate(unique_datasets[:20], 1):
                print(f"{i:3}. {dataset}")
        
        # ============= ADDITIONAL PAGE INFORMATION =============
        print("\n" + "=" * 70)
        print("ADDITIONAL PAGE INFORMATION")
        print("=" * 70)
        
        # Look for specific page elements
        title = soup.find('title')
        if title:
            print(f"Page Title: {title.text.strip()}")
        
        # Look for any headings
        headings = soup.find_all(['h1', 'h2', 'h3'])
        if headings:
            print(f"\nMain headings found: {len(headings)}")
            for h in headings[:5]:  # Show first 5
                print(f"  - {h.text.strip()}")
        
        return {
            'soup': soup,
            'tables': tables,
            'datasets': unique_datasets,
            'dataset_links': dataset_links
        }
        
    except Exception as e:
        print(f"Error: {e}")
        return None


if __name__ == "__main__":
    result = scrape_uci_datasets()
    
    if result:
        print("\n" + "=" * 70)
        print("SCRAPING COMPLETED SUCCESSFULLY!")
        print("=" * 70)