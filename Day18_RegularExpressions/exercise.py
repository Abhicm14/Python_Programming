import re

#What is the most frequent word in the following paragraph?

paragraph = '''I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'''

# Find all words
words = re.findall(r'\b\w+\b', paragraph)

# Count manually
word_dict = {}
for word in words:
    word_lower = word.lower()
    if word_lower in word_dict:
        word_dict[word_lower] += 1
    else:
        word_dict[word_lower] = 1

# Convert to list of tuples and sort
sorted_word_count = sorted(word_dict.items(), key=lambda x: x[1], reverse=True)

print("Word Frequency:")
for count, word in [(count, word) for word, count in sorted_word_count]:
    print(f"({count}, '{word}')")

#The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in the negative direction, 0 at origin, 4 and 8 in the positive direction. Extract these numbers from this whole text and find the distance between the two furthest particles.

text = '''The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in the negative direction, 0 at origin, 4 and 8 in the positive direction.'''

# Step 1: Extract all numbers (positive and negative)
pattern = r'-?\d+'
points_str = re.findall(pattern, text)
print(f"Extracted strings: {points_str}")

# Step 2: Convert strings to integers
points_int = [int(p) for p in points_str]
print(f"Converted to integers: {points_int}")

# Step 3: Sort the points
sorted_points = sorted(points_int)
print(f"Sorted points: {sorted_points}")

# Step 4: Find the furthest particles
leftmost = sorted_points[0]   # First element (minimum)
rightmost = sorted_points[-1]  # Last element (maximum)
print(f"Leftmost: {leftmost}, Rightmost: {rightmost}")

# Step 5: Calculate distance
distance = rightmost - leftmost
print(f"Distance: {rightmost} - ({leftmost}) = {distance}")

# Exercise 2
#Write a pattern which identifies if a string is a valid python variable


def is_valid_variable(name):
    """Check if a string is a valid Python variable name"""
    pattern = r'^[a-zA-Z_][a-zA-Z0-9_]*$'
    return bool(re.match(pattern, name))

print(is_valid_variable('first_name'))
print(is_valid_variable('first-name'))
print(is_valid_variable('1first_name'))
print(is_valid_variable('firstname'))

#Exercise 3
#Clean the following text. After cleaning, count three most frequent words in the string.
from collections import Counter

def clean_text(text):
    # Remove all special characters except letters, numbers, and spaces
    cleaned = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    
    # Replace multiple spaces with single space
    cleaned = re.sub(r'\s+', ' ', cleaned)
    
    # Strip leading/trailing spaces
    cleaned = cleaned.strip()
    
    return cleaned


def most_frequent_words(text):
    # Extract all words using regex
    words = re.findall(r'\b\w+\b', text)
    
    # Count word frequencies using Counter
    word_count = Counter(words)
    
    # Get top 3 most common words
    most_common = word_count.most_common(3)
    
    # Format as (count, word) instead of (word, count)
    result = [(count, word) for word, count in most_common]
    
    return result

# Given sentence
sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

# Clean the text
cleaned_text = clean_text(sentence)
print(cleaned_text)

# Find most frequent words
print(most_frequent_words(cleaned_text))