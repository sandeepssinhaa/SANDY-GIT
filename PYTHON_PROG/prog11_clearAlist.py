# Approach 1: using clear() function

mylist=[1,2,3,4,5,6,7,8,9]
print("Print list Before Clear function",mylist)
mylist.clear()
print("Print list After Clear function",mylist)

# Approach 2: Initializes the list with no value

mylist1=[1,2,3,4,5,6,7,8,9]
print("Print list Before initialization",mylist1)
mylist1=[]
print("Print list After initialization",mylist1)

# Approach 3: using " *=0 " This method deletes the list 

mylist2=[1,2,3,4,5,6,7,8,9]
print("Print list Before *=0",mylist2)
mylist2 *=0
print("Print list After *=0",mylist2)

# Approach 4: using "del command" This method deletes the list 

mylist3=[1,2,3,4,5,6,7,8,9]
print("Print list Before",mylist3)
del mylist3[1:3] #deleted 2,3 here
print("Print list After",mylist3)
del mylist3[:] # deleted all the values
print("Print list After",mylist3)