# Input : arr[] = {1,2,3}
# output: 6
# 1 + 2 + 3 = 6

# Approach 1: Using loop
mylist=[1,3,5,7,8,3,4,2]
total=0

for i in range(0, len(mylist)):
    total=total + mylist[i]
print("Total sum of the list using loop",total)

# Approach 2: using sum() method


arr=[1,2,3,4,5]
# It will add all the elements of array
print(sum(arr))
# if we want to add extra number to the array sum by 10
print(sum(arr,10)) 
# if we want to substract number to the array sum by 7
print(sum(arr,-7))

