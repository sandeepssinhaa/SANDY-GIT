# How To Clone or Copy a List

# Approach 1: using slicing method

mylist=[1,2,3,4,5,6,7,8,9]
print("Print list mylist using slicing",mylist)
copy_list=mylist[:]
print("Print list copy list using slicing",copy_list)

# Approach 2: using extend() method

mylist1=[1,2,3,4,5,6,7,8,9]
print("Print list mylist using extend()",mylist1)
copy_list1=[]
copy_list1.extend(mylist1)
print("Print list copy list using extend()",copy_list1)

# Approach 3: using list () method

mylist2=[1,2,3,4,5,6,7,8,9]
print("Print list mylist using list()",mylist2)
copy_list2=list(mylist2)
print("Print list copy list using list()",copy_list2)

# Approach 4: using copy () method

mylist3=[1,2,3,4,5,6,7,8,9]
print("Print list mylist using copy()",mylist3)
copy_list3=mylist3.copy()
print("Print list copy list using copy()",copy_list3)

# Approach 4: using list comprehension

mylist4=[1,2,3,4,5,6,7,8,9]
print("Print list mylist using list comprehension",mylist4)
copy_list4=[i for i in mylist4]
print("Print list copy list using list comprehension",copy_list4)