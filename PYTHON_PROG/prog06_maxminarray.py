# input : arr[] = {10,30,15}
# output here Max: 30 and Min : 10

arr=[10,20,40,60,70,30,90,58]

# getting max and min value through max and min function
print("The Max value is ", max(arr))
print("The Min value is ", min(arr))

max=arr[0]

# TO FIND NUMBER OF ELEMENT OF THE ARRAY by len function
n=len(arr)
print("LENTH OF THE LIST by len() method :", n)

# TO FIND LENTH OF THE LIST BY LOGIC
count=0

for i in arr:
    count=count + 1
print("LENTH OF THE LIST IS :", count)

# TO FIND THE BIGGER\MAX ELEMENT OF THE ARRAY
for i in range (1,n):
    if arr[i]>max:
        max=arr[i]
print("THE MAXIMUM VALUE OF THE ARRAY IS : ",max)

# TO FIND THE SMALLER\MIN ELEMENT OF THE ARRAY
min=arr[0]

for i in range (1,count):
    if arr[i]<min:
        max=arr[i]
print("THE MINIMUM VALUE OF THE ARRAY IS : ",min)