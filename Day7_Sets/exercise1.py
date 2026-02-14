# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}

#Find the length of the set it_companies
print(len(it_companies))

#Add 'Twitter' to it_companies
print(it_companies)
it_companies.add('Twitter')
print(it_companies)

#Insert multiple IT companies at once to the set it_companies
other_it_companies = {'Infosys', 'Zoom', 'Amazon', 'Capgemini', 'Samsung', 'LinkedIn', 'Google', 'Wipro', 'Accenture', 'TCS'}
it_companies.update(other_it_companies)
print(len(it_companies))
print(it_companies)

#Remove one of the companies from the set it_companies
it_companies.remove('LinkedIn')
print(len(it_companies))
print(it_companies)

#What is the difference between remove and discard
it_companies = {'Google', 'Amazon', 'Tesla', 'IBM'}
it_companies.remove('Tesla')   # ✅ Removes 'Tesla'
#it_companies.remove('Oracle')  # ❌ Raises KeyError: 'Oracle'

it_companies.discard('Tesla')   # ✅ Removes 'Tesla'
it_companies.discard('Oracle')  # ✅ No error, even though 'Oracle' not in set