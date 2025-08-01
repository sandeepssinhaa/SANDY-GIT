#  Find Sub string Presence in a String

#  find() method find the first occurace of the specified value and returns -1 if matching record not found

str="Welcome to the world of python programming"
sub_str="python"

print(str.find(sub_str)) # 24...the position from where the sub_str started

if (str.find(sub_str) == -1):
    print("STRING NOT FOUND")
else:
    print("STRING FOUND")

