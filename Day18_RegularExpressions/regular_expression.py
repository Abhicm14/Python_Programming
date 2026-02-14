#Day 18 : Regular Expression
import re 

#Methods in re Module
'''
    re.match()  : searches only in the beginning of the first line of the string and returns matched objects if found, else returns None.
    re.search   : Returns a match object if there is one anywhere in the string, including multiline strings.
    re.findall  : Returns a list containing all matches
    re.split    : Takes a string, splits it at the match points, returns a list
    re.sub      : Replaces one or many matches within a string
'''

#match()
'''
    # syntax
        re.match(substring, string, re.I)
        # substring is a string or a pattern, string is the text we look for a pattern , re.I is case ignore
'''
txt = 'I Love to teach python and C Programming'

match = re.match('I like to teach', txt, re.I)
print(match)

print()
match = re.match('I love to teach',txt,re.I)
print(match)

span = match.span()
print(span)

start,end = span
print(start,end)

substring = txt[start:end]
print(substring)

#search()
txt = '''Python is the most beautiful language that a human being has ever created. I recommend python for a first programming language'''

match = re.search('first',txt,re.I)
print(match)

span = match.span()
print(span) 

start, end = span
print(start, end)

substring = txt[start:end]
print(substring)

#findall()
txt = '''Python is the most beautiful language that a human being has ever created. I recommend python for a first programming language'''

matches = re.findall('language', txt, re.I)
print(matches)

matches = re.findall('python', txt, re.I)
print(matches)

#without re.I
matches = re.findall('Python|python', txt)
print(matches)  # ['Python', 'python']

matches = re.findall('[Pp]ython', txt)
print(matches)  # ['Python', 'python']

#sub()
match_replaced = re.sub('Python|python','C Programming',txt,re.I)
print(match_replaced)

txt = '''%I a%m te%%a%%che%r% a%n%d %% I l%o%ve te%ach%ing.
T%he%re i%s n%o%th%ing as r%ewarding a%s e%duc%at%i%ng a%n%d e%m%p%ow%er%ing p%e%o%ple.
I fo%und te%a%ching m%ore i%n%t%er%%es%ting t%h%an any other %jobs.
D%o%es thi%s m%ot%iv%a%te %y%o%u to b%e a t%e%a%cher?'''

matches = re.sub('%', '', txt)
print(matches)

#split()
txt = '''I am teacher and  I love teaching.
There is nothing as rewarding as educating and empowering people.
I found teaching more interesting than any other jobs.
Does this motivate you to be a teacher?'''
print(re.split('\n', txt))


