# How To Reverse Words in a String

StrWord="Welcome to the python world"

words=StrWord.split(" ")

print(words)   #  ['Welcome', 'to', 'the', 'python', 'world']

words=words[-1::-1] 
print(words)  # ['world', 'python', 'the', 'to', 'Welcome']

outputstr=' '.join(words)

print(outputstr) # world python the to Welcome