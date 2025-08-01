# Multiply All Numbers in the List
from loguru import logger

# Approach 1: using loop

mylist=[1,3,5,7,8,3,4,2]
total=1

for i in range(0, len(mylist)):
    total=total * mylist[i]
logger.info(f"Total Value of list multiplication : {total}")

# Approach 2: using traversal

mylist1=[1,3,5,7,8,3,4]
total1=1

for i in mylist1:
    total1=total1 * i
logger.info("Total Value of list multiplication :{}".format(total1))

# Approach 3: using numpy.prod(), import numpy package, pip install numpy from terminal

import numpy

mylist2=[1,3,5,7,8,3]
total2=numpy.prod(mylist2)
print("Total Value of list multiplication :",total2)