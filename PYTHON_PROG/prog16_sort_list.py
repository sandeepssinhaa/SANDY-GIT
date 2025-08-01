# sort the element in the list and Find Smallest & Largest Numbers in a List
from loguru import logger

# Approach 1: using sort methond and geting first and last element

mylist=[1,3,5,7,8,3,4,2]

mylist.sort()
logger.info("My sorted list in ascending by default {}".format(mylist))
logger.info(f"My sorted list in ascending by default {mylist}".format(mylist))
print("Smallest number of the list is :",mylist[0])
print("Biggest number of the list is :",mylist[-1])

# Approach 2: using max and min function

mylist=[1,3,5,7,8,3,4,2]

print("Smallest number of the list using min function :",min(mylist))
print("Biggest number of the list using max function :",max(mylist))