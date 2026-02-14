#Extract all incoming email addresses as a list from the email_exchange_big.txt file.
import re

def extract_emails(filename: str):
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()

    # simple email regex
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    emails = re.findall(pattern, text)
    # remove duplicates while keeping order
    seen = set()
    unique_emails = []
    for e in emails:
        if e not in seen:
            seen.add(e)
            unique_emails.append(e)
    return unique_emails


emails = extract_emails('./files/email_exchanges_big.txt')
print(len(emails))
print(emails[:20])  # preview

#Find the most common words in the English language. Call the name of your function find_most_common_words, it will take two parameters - a string or a file and a positive integer, indicating the number of words. Your function will return an array of tuples in descending order. Check the output
import os
import re
from collections import Counter

def normalize_text(text: str) -> list[str]:
    # lower, remove punctuation except apostrophes inside words, then split
    text = text.lower()
    # replace non-letters with space
    text = re.sub(r"[^a-z0-9']+", ' ', text)
    words = text.split()
    return words

def find_most_common_words(source: str, n: int = 10):
    # detect if source is a file path
    if os.path.exists(source):
        with open(source, 'r', encoding='utf-8') as f:
            text = f.read()
    else:
        text = source

    words = normalize_text(text)
    counter = Counter(words)
    most_common = counter.most_common(n)
    # (count, word) format
    return [(count, word) for word, count in most_common]


# Example with a sample file
print(find_most_common_words('./files/sample.txt', 10))
print(find_most_common_words('./files/sample.txt', 5))

'''
Use the function, find_most_frequent_words to find:
    The ten most frequent words used in Obama's speech
    The ten most frequent words used in Michelle's speech
    The ten most frequent words used in Trump's speech
    The ten most frequent words used in Melina's speech
'''
def ten_most_frequent_in_file(path: str):
    return find_most_common_words(path, 10)

print("Obama:", ten_most_frequent_in_file('./files/obama_speech.txt'))
print("Michelle:", ten_most_frequent_in_file('./files/michelle_obama_speech.txt'))
print("Trump:", ten_most_frequent_in_file('./files/donald_speech.txt'))
print("Melina:", ten_most_frequent_in_file('./files/melina_trump_speech.txt'))
print()

#Write a python application that checks similarity between two texts. It takes a file or a string as a parameter and it will evaluate the similarity of the two texts. For instance check the similarity between the transcripts of Michelle's and Melina's speech. You may need a couple of functions, function to clean the text(clean_text), function to remove support words(remove_support_words) and finally to check the similarity(check_text_similarity). List of stop words are in the data directory
def load_stop_words(filename='./files/stop_words.py'):
    with open(filename, 'r', encoding='utf-8') as f:
        # support formats: one per line, or comma separated
        text = f.read()
    # split by newline and comma
    raw = re.split(r'[\s,]+', text)
    return set(w.strip().lower() for w in raw if w.strip())

STOP_WORDS = load_stop_words()
print(STOP_WORDS)
print()

def clean_text(text: str) -> list[str]:
    words = normalize_text(text)
    return words

def remove_support_words(words: list[str], stop_words: set[str] = None) -> list[str]:
    if stop_words is None:
        stop_words = STOP_WORDS
    return [w for w in words if w not in stop_words]

def text_to_clean_tokens(source: str) -> list[str]:
    if os.path.exists(source):
        with open(source, 'r', encoding='utf-8') as f:
            text = f.read()
    else:
        text = source
    words = clean_text(text)
    words = remove_support_words(words)
    return words

def check_text_similarity(src1: str, src2: str) -> float:
    """
    Returns Jaccard similarity between 0 and 1.
    src1, src2 can be file paths or raw strings.
    """
    tokens1 = set(text_to_clean_tokens(src1))
    tokens2 = set(text_to_clean_tokens(src2))

    if not tokens1 and not tokens2:
        return 1.0
    if not tokens1 or not tokens2:
        return 0.0

    intersection = tokens1 & tokens2
    union = tokens1 | tokens2
    similarity = len(intersection) / len(union)
    return similarity


# Example: similarity between Michelle's and Melina's speeches
michelle_file = './files/michelle_obama_speech.txt'
melina_file = './files/melina_trump_speech.txt'
sim_score = check_text_similarity(michelle_file, melina_file)
print("Similarity (Michelle vs Melina):", sim_score)


#Find the 10 most repeated words in the romeo_and_juliet.txt
print(find_most_common_words('./files/romeo_and_juliet.txt', 10))

'''
Read the hacker news csv file and find out:
    Count the number of lines containing python or Python
    Count the number lines containing JavaScript, javascript or Javascript
    Count the number lines containing Java and not JavaScript
'''
def hacker_news_counts(filename: str):
    python_count = 0
    js_count = 0
    java_only_count = 0

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            lower = line.lower()

            # python or Python
            if 'python' in lower:
                python_count += 1

            # javascript, JavaScript, etc.
            if 'javascript' in lower:
                js_count += 1

            # Java but not JavaScript
            # To avoid matching "javascript" as "java", we check carefully.
            # One simple way: look for 'java' but ensure 'javascript' not in line
            if 'java' in lower and 'javascript' not in lower:
                java_only_count += 1

    return python_count, js_count, java_only_count


python_lines, js_lines, java_only_lines = hacker_news_counts('./files/hacker_news.csv')
print("Lines containing python/Python:", python_lines)
print("Lines containing JavaScript/javascript/Javascript:", js_lines)
print("Lines containing Java and not JavaScript:", java_only_lines)



