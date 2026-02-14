#Create an empty tuple
empty_tuple = ()
empty_tuple = tuple()

#Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
brothers = ('Amruth','Amar','Deviprasad','Vishal','Kushal')
sisters = ('Shambhavi','Bhavani','Sannidhi','Apeksha','Ankitha')

#Join brothers and sisters tuples and assign it to siblings
siblings = brothers + sisters
print(siblings)

#How many siblings do you have?
print(len(siblings))

#Modify the siblings tuple and add the name of your father and mother and assign it to family_members
family_members = list(siblings)
family_members.append('Mallikarjuna')
family_members.append('shridevi')
print(family_members)
