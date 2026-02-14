import re

# ============================================================
# []: A set of characters
# ============================================================

print("=" * 60)
print("[] - SET OF CHARACTERS EXAMPLES")
print("=" * 60)

# [a-c] means, a or b or c
text1 = "apple banana cherry dog"
pattern1 = r'[a-c]'
matches1 = re.findall(pattern1, text1)
print(f"\n[a-c] - Find a, b, or c in '{text1}'")
print(f"Matches: {matches1}")  # ['a', 'b', 'a', 'a', 'a', 'c', 'a']

# [a-z] means, any letter from a to z (lowercase)
text2 = "Hello World 123"
pattern2 = r'[a-z]'
matches2 = re.findall(pattern2, text2)
print(f"\n[a-z] - Find lowercase letters in '{text2}'")
print(f"Matches: {matches2}")  # ['e', 'l', 'l', 'o', 'o', 'r', 'l', 'd']

# [A-Z] means, any character from A to Z (uppercase)
text3 = "Hello World ABC"
pattern3 = r'[A-Z]'
matches3 = re.findall(pattern3, text3)
print(f"\n[A-Z] - Find uppercase letters in '{text3}'")
print(f"Matches: {matches3}")  # ['H', 'W', 'A', 'B', 'C']

# [0-3] means, 0 or 1 or 2 or 3
text4 = "Phone: 123-456-7890"
pattern4 = r'[0-3]'
matches4 = re.findall(pattern4, text4)
print(f"\n[0-3] - Find digits 0-3 in '{text4}'")
print(f"Matches: {matches4}")  # ['1', '2', '3', '0']

# [0-9] means any number from 0 to 9
text5 = "Order #12345 costs $99"
pattern5 = r'[0-9]'
matches5 = re.findall(pattern5, text5)
print(f"\n[0-9] - Find all digits in '{text5}'")
print(f"Matches: {matches5}")  # ['1', '2', '3', '4', '5', '9', '9']

# [A-Za-z0-9] any single character, that is a to z, A to Z or 0 to 9
text6 = "User@123! Hello_World"
pattern6 = r'[A-Za-z0-9]'
matches6 = re.findall(pattern6, text6)
print(f"\n[A-Za-z0-9] - Find alphanumeric characters in '{text6}'")
print(f"Matches: {matches6}")  # All letters and numbers, no special chars

# Additional [] examples
text7 = "The cat sat on the mat"
pattern7 = r'[csm]at'
matches7 = re.findall(pattern7, text7)
print(f"\n[csm]at - Find 'cat', 'sat', or 'mat' in '{text7}'")
print(f"Matches: {matches7}")  # ['cat', 'sat', 'mat']


# ============================================================
# \: Escape special characters
# ============================================================

print("\n" + "=" * 60)
print("\\ - ESCAPE SPECIAL CHARACTERS EXAMPLES")
print("=" * 60)

# \d means: match where the string contains digits (numbers from 0-9)
text8 = "I have 2 apples and 15 oranges"
pattern8 = r'\d'
matches8 = re.findall(pattern8, text8)
print(f"\n\\d - Find single digits in '{text8}'")
print(f"Matches: {matches8}")  # ['2', '1', '5']

# \d+ for multiple digits
pattern8b = r'\d+'
matches8b = re.findall(pattern8b, text8)
print(f"\\d+ - Find digit sequences: {matches8b}")  # ['2', '15']

# \D means: match where the string does not contain digits
text9 = "Hello123World456"
pattern9 = r'\D'
matches9 = re.findall(pattern9, text9)
print(f"\n\\D - Find non-digits in '{text9}'")
print(f"Matches: {matches9}")  # ['H', 'e', 'l', 'l', 'o', 'W', 'o', 'r', 'l', 'd']

# \D+ for sequences of non-digits
pattern9b = r'\D+'
matches9b = re.findall(pattern9b, text9)
print(f"\\D+ - Find non-digit sequences: {matches9b}")  # ['Hello', 'World']

# \s - whitespace characters
text10 = "Hello World\tTab\nNewline"
pattern10 = r'\s'
matches10 = re.findall(pattern10, text10)
print(f"\n\\s - Find whitespace in '{repr(text10)}'")
print(f"Matches: {matches10}")  # [' ', '\t', '\n']

# \S - non-whitespace characters
pattern10b = r'\S+'
matches10b = re.findall(pattern10b, text10)
print(f"\\S+ - Find non-whitespace sequences: {matches10b}")

# \w - word characters (alphanumeric + underscore)
text11 = "user_name@email.com"
pattern11 = r'\w+'
matches11 = re.findall(pattern11, text11)
print(f"\n\\w+ - Find word characters in '{text11}'")
print(f"Matches: {matches11}")  # ['user_name', 'email', 'com']

# \W - non-word characters
pattern11b = r'\W'
matches11b = re.findall(pattern11b, text11)
print(f"\\W - Find non-word characters: {matches11b}")  # ['@', '.']

# Escaping special characters like . and $
text12 = "Price is $99.99"
pattern12 = r'\$\d+\.\d+'
matches12 = re.findall(pattern12, text12)
print(f"\n\\$\\d+\\.\\d+ - Find price in '{text12}'")
print(f"Matches: {matches12}")  # ['$99.99']


# ============================================================
# . : Any character except new line character(\n)
# ============================================================

print("\n" + "=" * 60)
print(". - ANY CHARACTER EXCEPT NEWLINE EXAMPLES")
print("=" * 60)

# Single dot matches any character
text13 = "cat cot cut c@t c1t"
pattern13 = r'c.t'
matches13 = re.findall(pattern13, text13)
print(f"\nc.t - Match 'c' + any char + 't' in '{text13}'")
print(f"Matches: {matches13}")  # ['cat', 'cot', 'cut', 'c@t', 'c1t']

# Multiple dots
text14 = "abcdef"
pattern14 = r'a..d'
matches14 = re.findall(pattern14, text14)
print(f"\na..d - Match 'a' + 2 chars + 'd' in '{text14}'")
print(f"Matches: {matches14}")  # ['abcd']

# Dot doesn't match newline
text15 = "Hello\nWorld"
pattern15 = r'Hello.World'
match15 = re.search(pattern15, text15)
print(f"\nHello.World - Try to match across newline in '{repr(text15)}'")
print(f"Match: {match15}")  # None (doesn't match)

# Using re.DOTALL flag to match newline too
match15b = re.search(pattern15, text15, re.DOTALL)
print(f"With re.DOTALL flag: {match15b.group() if match15b else None}")


# ============================================================
# ^: Starts with
# ============================================================

print("\n" + "=" * 60)
print("^ - STARTS WITH EXAMPLES")
print("=" * 60)

# ^substring - starts with a word
text16 = "love is beautiful"
pattern16 = r'^love'
match16 = re.search(pattern16, text16)
print(f"\n^love - Check if '{text16}' starts with 'love'")
print(f"Match: {match16.group() if match16 else None}")  # 'love'

# Negative example
text17 = "I love Python"
match17 = re.search(pattern16, text17)
print(f"^love - Check if '{text17}' starts with 'love'")
print(f"Match: {match17}")  # None

# ^ inside [] means NOT
text18 = "abcdef123"
pattern18 = r'[^abc]'  # Not a, not b, not c
matches18 = re.findall(pattern18, text18)
print(f"\n[^abc] - Find characters that are NOT a, b, or c in '{text18}'")
print(f"Matches: {matches18}")  # ['d', 'e', 'f', '1', '2', '3']

# [^0-9] - not digits
text19 = "Hello123World"
pattern19 = r'[^0-9]+'
matches19 = re.findall(pattern19, text19)
print(f"\n[^0-9]+ - Find non-digit sequences in '{text19}'")
print(f"Matches: {matches19}")  # ['Hello', 'World']

# Multiple starts with examples
sentences = [
    "Python is great",
    "Java is also good",
    "Python programming",
    "I use Python"
]
pattern20 = r'^Python'
print(f"\n^Python - Check which sentences start with 'Python':")
for sentence in sentences:
    match = re.search(pattern20, sentence)
    print(f"  '{sentence}': {'Yes' if match else 'No'}")


# ============================================================
# $: Ends with
# ============================================================

print("\n" + "=" * 60)
print("$ - ENDS WITH EXAMPLES")
print("=" * 60)

# substring$ - ends with a word
text21 = "I am in love"
pattern21 = r'love$'
match21 = re.search(pattern21, text21)
print(f"\nlove$ - Check if '{text21}' ends with 'love'")
print(f"Match: {match21.group() if match21 else None}")  # 'love'

# Negative example
text22 = "love is everywhere"
match22 = re.search(pattern21, text22)
print(f"love$ - Check if '{text22}' ends with 'love'")
print(f"Match: {match22}")  # None

# Check file extensions
files = ["document.pdf", "image.png", "script.py", "data.pdf", "notes.txt"]
pattern23 = r'\.pdf$'
print(f"\n\\.pdf$ - Find files ending with '.pdf':")
for file in files:
    match = re.search(pattern23, file)
    print(f"  '{file}': {'PDF file' if match else 'Not PDF'}")

# Combining ^ and $
text24 = "hello"
pattern24 = r'^hello$'
match24 = re.search(pattern24, text24)
print(f"\n^hello$ - Check if '{text24}' is exactly 'hello'")
print(f"Match: {match24.group() if match24 else None}")  # 'hello'

text25 = "hello world"
match25 = re.search(pattern24, text25)
print(f"^hello$ - Check if '{text25}' is exactly 'hello'")
print(f"Match: {match25}")  # None


# ============================================================
# *: Zero or more times
# ============================================================

print("\n" + "=" * 60)
print("* - ZERO OR MORE TIMES EXAMPLES")
print("=" * 60)

# a* means 'a' can appear zero or more times
text26 = "bt bat baat baaat bt"
pattern26 = r'ba*t'
matches26 = re.findall(pattern26, text26)
print(f"\nba*t - Match 'b' + zero or more 'a' + 't' in '{text26}'")
print(f"Matches: {matches26}")  # ['bt', 'bat', 'baat', 'baaat', 'bt']

# .* matches any characters (greedy)
text27 = "Hello World Python Programming"
pattern27 = r'Hello.*Python'
match27 = re.search(pattern27, text27)
print(f"\nHello.*Python - Match everything between Hello and Python")
print(f"Match: {match27.group() if match27 else None}")

# [0-9]* - zero or more digits
text28 = "abc 123 def456 ghi"
pattern28 = r'[a-z]+[0-9]*'
matches28 = re.findall(pattern28, text28)
print(f"\n[a-z]+[0-9]* - Match letters followed by optional digits in '{text28}'")
print(f"Matches: {matches28}")

# Practical: Match optional 's' for plural
text29 = "1 cat and 3 cats"
pattern29 = r'cats*'
matches29 = re.findall(pattern29, text29)
print(f"\ncats* - Match 'cat' or 'cats' in '{text29}'")
print(f"Matches: {matches29}")  # ['cat', 'cats']


# ============================================================
# +: One or more times
# ============================================================

print("\n" + "=" * 60)
print("+ - ONE OR MORE TIMES EXAMPLES")
print("=" * 60)

# a+ means at least one 'a'
text30 = "bt bat baat baaat bt"
pattern30 = r'ba+t'
matches30 = re.findall(pattern30, text30)
print(f"\nba+t - Match 'b' + one or more 'a' + 't' in '{text30}'")
print(f"Matches: {matches30}")  # ['bat', 'baat', 'baaat'] - no 'bt'

# \d+ - one or more digits
text31 = "Order 123, Item 45, Qty 6"
pattern31 = r'\d+'
matches31 = re.findall(pattern31, text31)
print(f"\n\\d+ - Find all number sequences in '{text31}'")
print(f"Matches: {matches31}")  # ['123', '45', '6']

# \w+ - one or more word characters
text32 = "hello_world foo-bar test123"
pattern32 = r'\w+'
matches32 = re.findall(pattern32, text32)
print(f"\n\\w+ - Find all words in '{text32}'")
print(f"Matches: {matches32}")

# Difference between * and +
text33 = "ac abc abbc abbbc"
pattern33a = r'ab*c'  # b is optional
pattern33b = r'ab+c'  # at least one b
print(f"\nCompare * and + with '{text33}':")
print(f"ab*c matches: {re.findall(pattern33a, text33)}")  # ['ac', 'abc', 'abbc', 'abbbc']
print(f"ab+c matches: {re.findall(pattern33b, text33)}")  # ['abc', 'abbc', 'abbbc']


# ============================================================
# ?: Zero or one time (optional)
# ============================================================

print("\n" + "=" * 60)
print("? - ZERO OR ONE TIME EXAMPLES")
print("=" * 60)

# a? means 'a' can appear zero or one time
text34 = "color colour"
pattern34 = r'colou?r'
matches34 = re.findall(pattern34, text34)
print(f"\ncolou?r - Match both 'color' and 'colour' in '{text34}'")
print(f"Matches: {matches34}")  # ['color', 'colour']

# Optional https
text35 = "Visit http://example.com or https://secure.com"
pattern35 = r'https?://\w+\.\w+'
matches35 = re.findall(pattern35, text35)
print(f"\nhttps?:// - Match http or https URLs in '{text35}'")
print(f"Matches: {matches35}")

# Optional negative sign
text36 = "Numbers: 42, -17, 100, -5"
pattern36 = r'-?\d+'
matches36 = re.findall(pattern36, text36)
print(f"\n-?\\d+ - Match positive or negative numbers in '{text36}'")
print(f"Matches: {matches36}")  # ['42', '-17', '100', '-5']

# Non-greedy matching with ?
text37 = "<div>content</div><div>more</div>"
pattern37a = r'<div>.*</div>'   # Greedy
pattern37b = r'<div>.*?</div>'  # Non-greedy
print(f"\nGreedy vs Non-greedy in '{text37}':")
print(f"<div>.*</div> (greedy): {re.findall(pattern37a, text37)}")
print(f"<div>.*?</div> (non-greedy): {re.findall(pattern37b, text37)}")


# ============================================================
# {n}: Exactly n times
# ============================================================

print("\n" + "=" * 60)
print("{n} - EXACTLY N TIMES EXAMPLES")
print("=" * 60)

# {3} - exactly 3 characters
text38 = "aa aaa aaaa aaaaa"
pattern38 = r'a{3}'
matches38 = re.findall(pattern38, text38)
print(f"\na{{3}} - Match exactly 3 'a's in '{text38}'")
print(f"Matches: {matches38}")

# \d{4} - exactly 4 digits (like a year)
text39 = "Born in 1990, graduated in 2012, now 2024"
pattern39 = r'\d{4}'
matches39 = re.findall(pattern39, text39)
print(f"\n\\d{{4}} - Find 4-digit years in '{text39}'")
print(f"Matches: {matches39}")  # ['1990', '2012', '2024']

# Phone number pattern
text40 = "Call 555-1234 or 555-5678"
pattern40 = r'\d{3}-\d{4}'
matches40 = re.findall(pattern40, text40)
print(f"\n\\d{{3}}-\\d{{4}} - Find phone numbers in '{text40}'")
print(f"Matches: {matches40}")

# Zip code pattern
text41 = "ZIP: 12345 or 12345-6789"
pattern41 = r'\d{5}'
matches41 = re.findall(pattern41, text41)
print(f"\n\\d{{5}} - Find 5-digit zip codes in '{text41}'")
print(f"Matches: {matches41}")


# ============================================================
# {n,}: At least n times
# ============================================================

print("\n" + "=" * 60)
print("{n,} - AT LEAST N TIMES EXAMPLES")
print("=" * 60)

# {3,} - at least 3 characters
text42 = "a aa aaa aaaa aaaaa"
pattern42 = r'a{3,}'
matches42 = re.findall(pattern42, text42)
print(f"\na{{3,}} - Match 3 or more 'a's in '{text42}'")
print(f"Matches: {matches42}")  # ['aaa', 'aaaa', 'aaaaa']

# \d{2,} - at least 2 digits
text43 = "1 12 123 1234"
pattern43 = r'\d{2,}'
matches43 = re.findall(pattern43, text43)
print(f"\n\\d{{2,}} - Find numbers with 2+ digits in '{text43}'")
print(f"Matches: {matches43}")  # ['12', '123', '1234']

# Word with at least 5 letters
text44 = "I love programming and code"
pattern44 = r'\b\w{5,}\b'
matches44 = re.findall(pattern44, text44)
print(f"\n\\w{{5,}} - Find words with 5+ characters in '{text44}'")
print(f"Matches: {matches44}")


# ============================================================
# {n,m}: Between n and m times
# ============================================================

print("\n" + "=" * 60)
print("{n,m} - BETWEEN N AND M TIMES EXAMPLES")
print("=" * 60)

# {3,8} - 3 to 8 characters
text45 = "a aa aaa aaaa aaaaa aaaaaa aaaaaaa aaaaaaaa aaaaaaaaa"
pattern45 = r'a{3,8}'
matches45 = re.findall(pattern45, text45)
print(f"\na{{3,8}} - Match 3 to 8 'a's")
print(f"Matches: {matches45}")

# Password validation (6-12 characters)
passwords = ["abc", "password", "verylongpassword", "admin1"]
pattern46 = r'^\w{6,12}$'
print(f"\n\\w{{6,12}} - Validate password length (6-12 chars):")
for pwd in passwords:
    match = re.match(pattern46, pwd)
    print(f"  '{pwd}': {'Valid' if match else 'Invalid'}")

# Phone numbers with area code
text47 = "Numbers: 1234567890, 123-456-7890, 12345"
pattern47 = r'\d{3,4}[-.]?\d{3,4}[-.]?\d{4}'
matches47 = re.findall(pattern47, text47)
print(f"\nPhone number pattern: {matches47}")

# {0,1} is same as ?
text48 = "color colour"
pattern48 = r'colou{0,1}r'
matches48 = re.findall(pattern48, text48)
print(f"\ncolou{{0,1}}r (same as colou?r): {matches48}")


# ============================================================
# |: Either or (Alternation)
# ============================================================

print("\n" + "=" * 60)
print("| - EITHER OR EXAMPLES")
print("=" * 60)

# Simple either or
text49 = "I like apple and banana, but not orange"
pattern49 = r'apple|banana'
matches49 = re.findall(pattern49, text49)
print(f"\napple|banana - Find 'apple' or 'banana' in '{text49}'")
print(f"Matches: {matches49}")  # ['apple', 'banana']

# Multiple options
text50 = "The cat and dog played with the bird"
pattern50 = r'cat|dog|bird'
matches50 = re.findall(pattern50, text50)
print(f"\ncat|dog|bird - Find any pet in '{text50}'")
print(f"Matches: {matches50}")

# Date formats
text51 = "Dates: 2024-01-15, 01/15/2024, 15.01.2024"
pattern51 = r'\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4}|\d{2}\.\d{2}\.\d{4}'
matches51 = re.findall(pattern51, text51)
print(f"\nMultiple date formats: {matches51}")

# With groups for cleaner code
text52 = "Contact us via email or phone or chat"
pattern52 = r'email|phone|chat'
matches52 = re.findall(pattern52, text52)
print(f"\nemail|phone|chat: {matches52}")

# Matching different spellings
text53 = "I like grey and gray colors"
pattern53 = r'gr[ae]y'  # Alternative: r'grey|gray'
matches53 = re.findall(pattern53, text53)
print(f"\ngr[ae]y - Match 'grey' or 'gray': {matches53}")


# ============================================================
# (): Capture and group
# ============================================================

print("\n" + "=" * 60)
print("() - CAPTURE AND GROUP EXAMPLES")
print("=" * 60)

# Basic grouping
text54 = "John Smith and Jane Doe"
pattern54 = r'(\w+)\s(\w+)'
matches54 = re.findall(pattern54, text54)
print(f"\n(\\w+)\\s(\\w+) - Capture first and last names in '{text54}'")
print(f"Matches: {matches54}")  # [('John', 'Smith'), ('Jane', 'Doe')]

# Extracting parts of email
text55 = "Contact: john@example.com and jane@test.org"
pattern55 = r'(\w+)@(\w+)\.(\w+)'
matches55 = re.findall(pattern55, text55)
print(f"\n(\\w+)@(\\w+)\\.(\\w+) - Extract email parts in '{text55}'")
print(f"Matches: {matches55}")  # [('john', 'example', 'com'), ('jane', 'test', 'org')]

# Using groups with search
text56 = "My phone is 123-456-7890"
pattern56 = r'(\d{3})-(\d{3})-(\d{4})'
match56 = re.search(pattern56, text56)
if match56:
    print(f"\nPhone number groups in '{text56}':")
    print(f"  Full match: {match56.group(0)}")
    print(f"  Area code: {match56.group(1)}")
    print(f"  Exchange: {match56.group(2)}")
    print(f"  Number: {match56.group(3)}")

# Named groups
text57 = "Date: 2024-01-15"
pattern57 = r'(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})'
match57 = re.search(pattern57, text57)
if match57:
    print(f"\nNamed groups in date '{text57}':")
    print(f"  Year: {match57.group('year')}")
    print(f"  Month: {match57.group('month')}")
    print(f"  Day: {match57.group('day')}")

# Non-capturing groups (?:)
text58 = "http://example.com https://test.com"
pattern58 = r'(?:https?://)(\w+\.\w+)'
matches58 = re.findall(pattern58, text58)
print(f"\n(?:https?://)(\\w+\\.\\w+) - Capture only domain (not protocol):")
print(f"Matches: {matches58}")  # ['example.com', 'test.com']

# Backreference
text59 = "hello hello world world test"
pattern59 = r'\b(\w+)\s+\1\b'  # Find repeated words
matches59 = re.findall(pattern59, text59)
print(f"\n\\b(\\w+)\\s+\\1\\b - Find repeated words in '{text59}'")
print(f"Matches: {matches59}")  # ['hello', 'world']

# Groups with alternation
text60 = "gray grey"
pattern60 = r'gr(a|e)y'
matches60 = re.findall(pattern60, text60)
print(f"\ngr(a|e)y - Capture which vowel was used:")
print(f"Matches: {matches60}")  # ['a', 'e']


# ============================================================
# PRACTICAL EXAMPLES - COMBINING EVERYTHING
# ============================================================

print("\n" + "=" * 60)
print("PRACTICAL EXAMPLES - COMBINING PATTERNS")
print("=" * 60)

# Email validation
emails = ["test@example.com", "invalid@", "user.name@domain.org", "@nodomain.com", "good123@test.co.uk"]
email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
print("\nEmail Validation:")
for email in emails:
    is_valid = re.match(email_pattern, email)
    print(f"  {email}: {'Valid' if is_valid else 'Invalid'}")

# Phone number extraction
text61 = """
Contact us:
- Main: (555) 123-4567
- Alt: 555.987.6543
- Cell: 555-111-2222
- Intl: +1-555-333-4444
"""
phone_pattern = r'[\+]?[\d\s\(\)\.\-]+'
phones = re.findall(phone_pattern, text61)
print(f"\nPhone numbers found:")
for phone in phones:
    cleaned = phone.strip()
    if len(cleaned) >= 10:
        print(f"  {cleaned}")

# URL extraction
text62 = "Visit https://www.example.com or http://test.org/page?id=123"
url_pattern = r'https?://[^\s]+'
urls = re.findall(url_pattern, text62)
print(f"\nURLs found: {urls}")

# Password strength check
def check_password(password):
    checks = {
        'length': len(password) >= 8,
        'uppercase': bool(re.search(r'[A-Z]', password)),
        'lowercase': bool(re.search(r'[a-z]', password)),
        'digit': bool(re.search(r'\d', password)),
        'special': bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
    }
    return checks

passwords_to_check = ["weak", "Stronger1", "V3ryStr0ng!", "simple123"]
print("\nPassword Strength Check:")
for pwd in passwords_to_check:
    result = check_password(pwd)
    passed = sum(result.values())
    print(f"  '{pwd}': {passed}/5 checks passed - {result}")

# Extract data from HTML-like string
html = '<a href="https://example.com">Link 1</a><a href="https://test.org">Link 2</a>'
link_pattern = r'<a href="([^"]+)">([^<]+)</a>'
links = re.findall(link_pattern, html)
print(f"\nExtracted links from HTML:")
for url, text in links:
    print(f"  Text: '{text}' -> URL: {url}")

# Find and replace with groups
text63 = "John Smith, Jane Doe, Bob Wilson"
pattern63 = r'(\w+)\s(\w+)'
result63 = re.sub(pattern63, r'\2, \1', text63)  # Swap first and last name
print(f"\nSwap names: '{text63}' -> '{result63}'")

# Split with pattern
text64 = "apple;banana,orange:grape"
result64 = re.split(r'[;,:]', text64)
print(f"\nSplit by multiple delimiters: {result64}")

print("\n" + "=" * 60)
print("END OF REGULAR EXPRESSION EXAMPLES")
print("=" * 60)