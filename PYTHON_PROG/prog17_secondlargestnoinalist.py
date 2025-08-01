# Find 2nd Largest Number in a List

# Approach 1: sorting the list and get the first and last

mylist=[1,3,5,7,8,3,4,2]
mylist.sort()

print("My sorted list is ", mylist)

print("Largest number in a list is the last nunber :", mylist[-1])
print("Second Largest number in a list is the second last nunber :", mylist[-2])

# Approach 2: Using max method

mylist1=[1,3,5,7,8,3,4,2]
newlist=set (mylist1)

print(newlist)

newlist.remove(max(mylist1))

print(newlist)

print(max(newlist))