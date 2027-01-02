from collections import OrderedDict

glossary = OrderedDict()

glossary['tuple'] = 'an ordered collection that cannot be changed'
glossary['module'] = 'a file of Python code that you can import'
glossary['argument'] = 'a value you pass into a function'

# you can put glossary[] directly in the dictionary.

for key, value in glossary.items():
    print(f"{key.title()}:")
    print(f"{value[0].upper()}{value[1:]}.")