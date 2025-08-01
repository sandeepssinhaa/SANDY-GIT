# Count Occurrences of an element in a list
# Approach 1: Using count

mylist=[1,1,10,1,10,1,2,2,2,2,2,2,12,12,10,12,1,1,2,1,12,12]
num=int(input("enter the number you max occurance"))

print(num, "  has Occured :",mylist.count(num),"  times")

# Approach 2: Using loop

mylist1=[1,1,1,1,1,1,2,2,2,2,2,2,12,12,1,12,1,121,12,12]
num1=12
count=0

for i in range(0, len(mylist1)):
    if mylist1[i]==num1:
        count=count+1
print("{} has occured {} times".format(num1, count))

# Approach 3: using counter
from collections import Counter

mylist2=[10,1,10,1,10,1,2,2,2,2,2,2,12,12,10,12,1,1,2,1,12,12]
num2=10
dic=Counter(mylist2)

print("{} has occured {} times".format(num2, dic[num2]))

