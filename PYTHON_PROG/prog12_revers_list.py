# How To Reverse a List

# Approach 1: using "reverse() method" This method reverse the list 

mylist1=[1,2,3,4,5,6,7,8,9]
print("Print list Before reverse method",mylist1)
mylist1.reverse()
print("Print list After reverse method",mylist1)

# Approach 2: using "slicing technique" This method reverse the list 

mylist2=[1,2,3,4,5,6,7,8,9]
print("Print list Before slicing",mylist2)
reverse_list=mylist2[::-1]
print("Print list After slicing",reverse_list)