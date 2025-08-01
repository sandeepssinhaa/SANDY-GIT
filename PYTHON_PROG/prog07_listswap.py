
# how to swap first and last element of the list
# Approach 1: Temporary variable swapping technique

my_list=[12,35,9,56,24] # index starts from 0
size=len(my_list)

temp=my_list[0]
my_list[0]=my_list[size-1]
my_list[size-1]=temp

print("LIST AFTER SWAPPING swapping technique", my_list)

# Approach 2: by simple assigning in one line

my_list[0],my_list[-1] = my_list[-1],my_list[0]
my_list[1],my_list[-2] = my_list[-2],my_list[1]

print("LIST AFTER SWAPPING in simple assignment", my_list)

# Approach 3: using Tuple

get=(my_list[-1],my_list[0])  # packing 24 and 12
my_list[0],my_list[-1]=get # after packing we have done unpacking
print("LIST AFTER SWAPPING using Tuple", my_list)

# Approach 4: using * operand

start, *middle, end = my_list
my_list=[end, *middle, start]
print("LIST AFTER SWAPPING with * Operand", my_list)

# Approach 5: using pop() built in function

first=my_list.pop(0) # first contains 12
last= my_list.pop(-1) # last contains 24
print("LIST AFTER using pop() method", my_list)

my_list.insert(0,last)
my_list.append(first)

print("LIST AFTER SWAPPING with pop() method", my_list)
