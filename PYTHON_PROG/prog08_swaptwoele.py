 # swap any two elements in the list
# Approach 1: simple swap

my_list=[12,35,9,56,24] # index starts from 0

print(my_list)

my_list[1],my_list[3]=my_list[3],my_list[1]

print("FINAL LIST AFTER simple SWAP", my_list)

# Approach 2: using inbuilt list.pop() function

first=my_list.pop(1)
sec_ele=my_list.pop(3-1)
print("LIST AFTER POP FUNCITON",my_list)

my_list.insert(1, sec_ele)
my_list.insert(3, first)

print("FINAL LIST AFTER INSERT AFTER POP METHOND", my_list)

# Approach 3: Using tuple

get=(my_list[1],my_list[3])  # packing 24 and 12
my_list[3],my_list[1]=get # after packing we have done unpacking

print("FINAL LIST swap using tuple", my_list)