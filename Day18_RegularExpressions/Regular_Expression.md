# ============================================================================

# REGULAR EXPRESSION COMPLETE CHEAT SHEET

# ============================================================================

import re

# ============================================================================

# 1. BASIC PATTERNS

# ============================================================================

# Literal Characters - match exact text

pattern = r'hello' # Matches: "hello"
pattern = r'Python' # Matches: "Python"

# Dot (.) - matches any character except newline

pattern = r'h.t' # Matches: "hat", "hot", "h@t", "h1t"
pattern = r'...' # Matches: any 3 characters

# ============================================================================

# 2. CHARACTER CLASSES [ ]

# ============================================================================

pattern = r'[abc]' # Matches: 'a' OR 'b' OR 'c'
pattern = r'[a-z]' # Matches: any lowercase letter
pattern = r'[A-Z]' # Matches: any uppercase letter
pattern = r'[0-9]' # Matches: any digit
pattern = r'[a-zA-Z]' # Matches: any letter (upper or lower)
pattern = r'[a-zA-Z0-9]' # Matches: any letter or digit
pattern = r'[^abc]' # Matches: anything EXCEPT 'a', 'b', or 'c'
pattern = r'[^0-9]' # Matches: anything EXCEPT digits

# Examples:

text = "abc123XYZ"
re.findall(r'[a-z]', text) # ['a', 'b', 'c']
re.findall(r'[A-Z]', text) # ['X', 'Y', 'Z']
re.findall(r'[0-9]', text) # ['1', '2', '3']

# ============================================================================

# 3. PREDEFINED CHARACTER CLASSES (ESCAPE SEQUENCES)

# ============================================================================

pattern = r'\d' # Digit: [0-9]
pattern = r'\D' # NOT digit: [^0-9]
pattern = r'\w' # Word character: [a-zA-Z0-9_]
pattern = r'\W' # NOT word character: [^a-zA-Z0-9_]
pattern = r'\s' # Whitespace: [ \t\n\r\f\v]
pattern = r'\S' # NOT whitespace: [^ \t\n\r\f\v]

# Examples:

text = "Hello 123 World!"
re.findall(r'\d', text) # ['1', '2', '3']
re.findall(r'\w+', text) # ['Hello', '123', 'World']
re.findall(r'\s', text) # [' ', ' ']

# ============================================================================

# 4. ANCHORS (POSITION)

# ============================================================================

pattern = r'^hello' # Starts with "hello"
pattern = r'world$'         # Ends with "world"
pattern = r'^hello$' # Exact match "hello" (nothing else)
pattern = r'\bhello\b' # Word boundary (whole word "hello")
pattern = r'\Bhello\B' # NOT at word boundary

# Examples:

re.match(r'^Hello', 'Hello World') # Match (starts with)
re.match(r'^World', 'Hello World') # No match
re.search(r'World$', 'Hello World') # Match (ends with)
re.findall(r'\bcat\b', 'cat cats') # ['cat'] (whole word only)

# ============================================================================

# 5. QUANTIFIERS (REPETITION)

# ============================================================================

pattern = r'a\*' # 0 or more 'a'
pattern = r'a+' # 1 or more 'a'
pattern = r'a?' # 0 or 1 'a' (optional)
pattern = r'a{3}' # Exactly 3 'a's
pattern = r'a{2,5}' # 2 to 5 'a's
pattern = r'a{2,}' # 2 or more 'a's
pattern = r'a{,5}' # Up to 5 'a's

# Examples:

text = "a aa aaa aaaa"
re.findall(r'a{2}', text) # ['aa', 'aa', 'aa']
re.findall(r'a{3}', text) # ['aaa', 'aaa']
re.findall(r'a+', text) # ['a', 'aa', 'aaa', 'aaaa']

# Greedy vs Non-Greedy:

pattern = r'<._>' # Greedy (matches as much as possible)
pattern = r'<._?>' # Non-greedy (matches as little as possible)

text = "<div>Hello</div>"
re.findall(r'<._>', text) # ['<div>Hello</div>'] (greedy)
re.findall(r'<._?>', text) # ['<div>', '</div>'] (non-greedy)

# ============================================================================

# 6. ALTERNATION (OR)

# ============================================================================

pattern = r'cat|dog' # Matches: "cat" OR "dog"
pattern = r'apple|banana|orange' # Matches any of these fruits
pattern = r'(Mr|Ms|Mrs)\. Smith' # Mr. Smith, Ms. Smith, or Mrs. Smith

# Examples:

text = "I have a cat and a dog"
re.findall(r'cat|dog', text) # ['cat', 'dog']

# ============================================================================

# 7. GROUPS ( )

# ============================================================================

# Capturing Groups

pattern = r'(\d{3})-(\d{4})' # Capture area code and number
pattern = r'(\w+)@(\w+)\.(\w+)' # Capture email parts

# Examples:

text = "Call 555-1234"
match = re.search(r'(\d{3})-(\d{4})', text)
match.group(0) # '555-1234' (full match)
match.group(1) # '555' (first group)
match.group(2) # '1234' (second group)

# Named Groups

pattern = r'(?P<area>\d{3})-(?P<number>\d{4})'
match = re.search(pattern, "555-1234")
match.group('area') # '555'
match.group('number') # '1234'

# Non-Capturing Groups

pattern = r'(?:https?://)\w+' # Groups but doesn't capture

# ============================================================================

# 8. SPECIAL CHARACTERS (ESCAPING)

# ============================================================================

# These need to be escaped with backslash:

# . ^ $ \* + ? { } [ ] \ | ( )

pattern = r'\.' # Literal dot
pattern = r'\$' # Literal dollar sign
pattern = r'\*' # Literal asterisk
pattern = r'\(' # Literal parenthesis
pattern = r'\\' # Literal backslash

# Examples:

text = "Price: $99.99"
re.findall(r'\$\d+\.\d+', text) # ['$99.99']

# ============================================================================

# 9. LOOKAHEAD AND LOOKBEHIND

# ============================================================================

# Positive Lookahead (?=...)

pattern = r'\d+(?= dollars)' # Number followed by " dollars"

# Negative Lookahead (?!...)

pattern = r'\d+(?! dollars)' # Number NOT followed by " dollars"

# Positive Lookbehind (?<=...)

pattern = r'(?<=\$)\d+' # Number preceded by $

# Negative Lookbehind (?<!...)

pattern = r'(?<!\$)\d+' # Number NOT preceded by $

# Examples:

text = "I have $100 and 50 dollars"
re.findall(r'\d+(?= dollars)', text) # ['50']
re.findall(r'(?<=\$)\d+', text) # ['100']

# ============================================================================

# 10. FLAGS (MODIFIERS)

# ============================================================================

re.IGNORECASE or re.I # Case-insensitive matching
re.MULTILINE or re.M # ^ and $ match line start/end
re.DOTALL or re.S # . matches newline too
re.VERBOSE or re.X # Allow comments and whitespace
re.ASCII or re.A # ASCII-only matching
re.UNICODE or re.U # Unicode matching (default in Python 3)

# Examples:

re.findall(r'hello', 'Hello HELLO', re.I) # ['Hello', 'HELLO']
re.search(r'^world', 'hello\nworld', re.M) # Matches

# ============================================================================

# 11. COMMON PYTHON RE FUNCTIONS

# ============================================================================

# re.match() - Match at beginning of string

result = re.match(r'Hello', 'Hello World')

# re.search() - Search anywhere in string

result = re.search(r'World', 'Hello World')

# re.findall() - Find all matches (returns list)

result = re.findall(r'\d+', 'I have 2 apples and 5 oranges')

# re.finditer() - Find all matches (returns iterator)

for match in re.finditer(r'\d+', 'I have 2 apples'):
print(match.group())

# re.sub() - Replace matches

result = re.sub(r'\d+', 'X', 'Room 123') # 'Room X'

# re.split() - Split by pattern

result = re.split(r'[,;]', 'a,b;c') # ['a', 'b', 'c']

# re.compile() - Compile pattern for reuse

pattern = re.compile(r'\d+')
pattern.findall('123 abc 456')

# ============================================================================

# 12. PRACTICAL EXAMPLES

# ============================================================================

# Email validation

email*pattern = r'^[a-zA-Z0-9.*%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
re.match(email_pattern, 'user@example.com')

# Phone number (US)

phone_pattern = r'\d{3}-\d{3}-\d{4}'
re.findall(phone_pattern, 'Call 555-123-4567')

# URL extraction

url_pattern = r'https?://[^\s]+'
re.findall(url_pattern, 'Visit https://example.com')

# Extract numbers (including decimals)

number_pattern = r'-?\d+\.?\d\*'
re.findall(number_pattern, 'Price: $99.99, Discount: -10')

# Date (YYYY-MM-DD)

date_pattern = r'\d{4}-\d{2}-\d{2}'
re.findall(date_pattern, 'Date: 2024-01-15')

# HTML tags

html_pattern = r'<[^>]+>'
re.findall(html_pattern, '<div>Hello</div>')

# Password strength (8+ chars, uppercase, lowercase, digit)

password_pattern = r'^(?=._[a-z])(?=._[A-Z])(?=.\*\d).{8,}$'
re.match(password_pattern, 'SecurePass1')

# Extract words

word_pattern = r'\b\w+\b'
re.findall(word_pattern, 'Hello, World! How are you?')

# Remove special characters

clean_pattern = r'[^a-zA-Z0-9\s]'
re.sub(clean_pattern, '', 'Hello@World!')

# Find duplicated words

duplicate_pattern = r'\b(\w+)\s+\1\b'
re.findall(duplicate_pattern, 'hello hello world world')

# ============================================================================

# 13. QUICK REFERENCE TABLE

# ============================================================================

"""
┌─────────────┬──────────────────────────────────────────────────────┐
│ Pattern │ Description │
├─────────────┼──────────────────────────────────────────────────────┤
│ . │ Any character except newline │
│ ^ │ Start of string │
│ $ │ End of string │
│ \* │ 0 or more repetitions │
│ + │ 1 or more repetitions │
│ ? │ 0 or 1 repetition (optional) │
│ {n} │ Exactly n repetitions │
│ {n,m} │ n to m repetitions │
│ [abc] │ Character class (a or b or c) │
│ [^abc] │ Not in character class │
│ [a-z] │ Range (lowercase letters) │
│ \d │ Digit [0-9] │
│ \D │ Non-digit │
│ \w │ Word character [a-zA-Z0-9_] │
│ \W │ Non-word character │
│ \s │ Whitespace │
│ \S │ Non-whitespace │
│ \b │ Word boundary │
│ \B │ Non-word boundary │
│ | │ Alternation (OR) │
│ ( ) │ Capturing group │
│ (?:) │ Non-capturing group │
│ (?=) │ Positive lookahead │
│ (?!) │ Negative lookahead │
│ (?<=) │ Positive lookbehind │
│ (?<!) │ Negative lookbehind │
└─────────────┴──────────────────────────────────────────────────────┘
"""

# ============================================================================

# 14. TIPS AND BEST PRACTICES

# ============================================================================

# 1. Use raw strings (r'') for regex patterns

pattern = r'\d+' # Good
pattern = '\\d+' # Bad (need to escape backslashes)

# 2. Compile patterns if using multiple times

pattern = re.compile(r'\d+')
pattern.findall(text1)
pattern.findall(text2)

# 3. Use verbose mode for complex patterns

pattern = re.compile(r'''
\d{3} # Area code - # Separator
\d{4} # Phone number
''', re.VERBOSE)

# 4. Test your patterns online

# https://regex101.com/

# https://regexr.com/

# 5. Be specific rather than general

r'\d{3}-\d{4}' # Better than r'.\*'

# ============================================================================

# 15. COMMON MISTAKES TO AVOID

# ============================================================================

# ❌ Forgetting to escape special characters

pattern = r'.' # Matches any character
pattern = r'\.' # Matches literal dot

# ❌ Using \* when you mean +

r'\d\*' # Matches zero or more (including empty string)
r'\d+' # Matches one or more (better for numbers)

# ❌ Not using raw strings

r'\d+' # Correct
'\\d+' # Works but harder to read

# ❌ Greedy matching when you want non-greedy

r'<._>' # Greedy
r'<._?>' # Non-greedy

# ❌ Forgetting word boundaries

r'cat' # Matches "cat" in
