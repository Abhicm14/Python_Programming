age_list = [22, 19, 24, 25, 26, 24, 25, 24]

#Convert the ages to a set and compare the length of the list and the set, which one is bigger?
age_set = set(age_list)
len_age_set = len(age_set)
print(len_age_set)
len_age_list = len(age_list)
print(len_age_list)
print(len_age_list == len_age_set)

#Explain the difference between the following data types: string, list, tuple and set

# String
    # - A string is a sequence of characters used to store text.
    # - Ordered and immutable.
    # - Allows duplicates and supports indexing.

# List
    # - A list is an ordered collection of items (can be of mixed types).
    # - Mutable: you can change, add, or remove items.
    # - Allows duplicates and supports indexing.

# Tuple
    # - A tuple is similar to a list but immutable.
    # - Ordered and supports indexing.
    # - Allows duplicates, but you cannot modify its contents.

# Set
    # - A set is an unordered collection of unique elements.
    # - Mutable: you can add or remove items, but cannot have duplicates.
    # - Does NOT support indexing.

#Summary
    # String:     Ordered, Immutable, Allows Duplicates
    # List:       Ordered, Mutable, Allows Duplicates
    # Tuple:      Ordered, Immutable, Allows Duplicates
    # Set:        Unordered, Mutable, No Duplicates

#How many unique words have been used in the sentence? Use the split methods and set to get the unique words.
sentence = 'I am a teacher and I love to inspire and teach people.'
sentence = sentence.replace(".",'')
words = sentence.split()
unique_words = set(words)
print("Unique words:", unique_words)
print("Number of unique words:", len(unique_words))
