# Check if a string contains any special character

import re

str="welcome^#&^%%to the #%#$%$# python!@#%&*world"

regex=re.compile('[!@#$%^&*()_+~<>/|}{?~:]')

if (regex.search(str)== None):
    print("String does not contains SPECIAL CHARACTERS")
else:
    print("STRING CONTAINS SPECIAL CHARACTERS")