    import pprint

people = {}

#Dicionário de dicionários também é conhecido como tabela
people['Ford'] = {
    'Name' : 'Ford Perfect',
    'Gender' : 'Male',
    'Occupation' : 'Researcher',
    'Home Planet' : 'Betelgeuse Seven'
    }

people['Arthur'] = {
    'Name' : 'Arthur Dent',
    'Gender' : 'Male',
    'Occupation' : 'Sandwich-Maker',
    'Home Planet' : 'Earth'
    }

people['Trillian'] = {
    'Name' : 'Tricia McMillan',
    'Gender' : 'Female',
    'Occupation' : 'Mathematician',
    'Home Planet' : 'Earth'
    }

people['Robot'] = {
    'Name' : 'Marvin',
    'Gender' : 'Unknown',
    'Occupation' : 'Paranoid Android',
    'Home Planet' : 'Unknown'
    }

pprint.pp(people)
pprint.pprint(people)
print("\n")
pprint.pprint(people['Arthur']['Occupation'])
