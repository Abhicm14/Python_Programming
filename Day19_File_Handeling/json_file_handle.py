import json

#Changing JSON to Dictionary
#JSON
person_json = '''{
        "name" : "Abhishek",
        "Country" : "India",
        "City" : "Bengaluru",
        "Skills" : ["C Programming", "Shell Scripting", "Python"]
}'''

person_dct = json.loads(person_json)
print(type(person_dct))
print(person_dct)
print(person_dct['name']) 
print(person_dct['Skills'])        
print(person_dct['Skills'][0]) 

#Changing Dictionary to JSON
#Dictonary
person = {
        "name" : "Abhishek",
        "Country" : "India",
        "City" : "Bengaluru",
        "Skills" : ["C Programming", "Shell Scripting", "Python"]
}
person_json = json.dumps(person, indent=4) # indent could be 2, 4, 8. It beautifies the json
print(type(person_json))
print(person_json)

#Saving as JSON File
with open('./data/json_example.json', 'w', encoding='utf-8') as f:
    json.dump(person, f, ensure_ascii=False, indent=4)

#file with csv Extension
import csv
with open('./data/csv_example.csv') as f:
    csv_reader = csv.reader(f, delimiter=',') # we use, reader method to read csv
    line_count = 0
    for row in csv_reader:
        if line_count == 0:
            print(f'Column names are :{", ".join(row)}')
            line_count += 1
        else:
            print(
                f'\t{row[0]} is a teachers. He lives in {row[1]}, {row[2]}.')
            line_count += 1
    print(f'Number of lines:  {line_count}')

#file with xlsx Extension


#File with xml extension
import xml.etree.ElementTree as ET
tree = ET.parse('./data/xml_example.xml')
root = tree.getroot()
print('Root tag:', root.tag)
print('Attribute:', root.attrib)
for child in root:
    print('field: ', child.tag)