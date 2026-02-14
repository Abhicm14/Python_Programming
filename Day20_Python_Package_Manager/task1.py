import requests
from collections import Counter
import re 

def get_top_10_words_romeo_juliet():

    print("=" * 80)
    print("Romeo and Juliet text and find the 10 most frequent words")
    print("=" * 80)
    
    # Fixed URL
    url = 'https://www.gutenberg.org/cache/epub/1112/pg1112.txt' 

    try:
        response = requests.get(url)
        response.raise_for_status()
        text = response.text

        # Remove Project Gutenberg header and footer
        start_marker = "*** START OF THIS PROJECT GUTENBERG"
        end_marker = "*** END OF THIS PROJECT GUTENBERG"

        start_idx = text.find(start_marker)
        end_idx = text.find(end_marker)

        if start_idx != -1:
            text = text[start_idx:]
        if end_idx != -1:
            text = text[:end_idx]

        text = text.lower()
        words = re.findall(r'\b[a-z]+\b', text)

        word_counts = Counter(words)
        top_10 = word_counts.most_common(10)

        print(f"\nTop 10 most frequent words:\n")
        print(f"{'Rank' : <6} {'Word':<15} {'Frequency'}")
        print("-" * 40)
        for i, (word, count) in enumerate(top_10, 1):
            print(f"{i:<6} {word:<15} {count}")

        print(f"\nTotal words analyzed : {len(words)}")
        print(f"Unique words : {len(word_counts)}")

        return top_10

    except Exception as e:
        print(f"Error : {e}")
        return None

if __name__ == "__main__":
    get_top_10_words_romeo_juliet()