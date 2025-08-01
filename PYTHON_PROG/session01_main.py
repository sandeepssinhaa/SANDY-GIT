# loguru library we need to install from terminal pip install loguru
from loguru import logger 

# print("PROGRAMMING AASAN HAI")
length=100
LENGTH=400.5
labour_name= 'Sandy'
# print(id(length), id(LENGTH))

# It automatically interprets the data types in python, so it is called Interpreted language
print(type(length),type(LENGTH), type(labour_name))

print('''MY HOME IS GOOD
      IT IS IN PARK INFINIA''')
# if we use '''then we can print the data in next line just by pressing enter'''
print("MY HOME IS GOOD IT IS IN PARK INFINIA \t \"IT IS 3BHK\"")

# if we want  "double quotes" in print then we have to use escape character forward slash \

# f string, .format method

print(F" COST OF PER UNIT IS {LENGTH}")

# WE CAN USE .format method also for same results. Either F string or .foramt() method

print(" COST OF PER UNIT IS {}".format(LENGTH))

# suppose if we assign 3 variable then we have to write like below

print(f" COST OF PER UNIT IS {LENGTH} {length} {labour_name}")

print(" COST OF PER UNIT IS {} {} {}".format(LENGTH,length,labour_name))


# logging to print the line number, we need to import logger


logger.info(f" COST OF PER UNIT IS {LENGTH} {length} {labour_name}")

print("\"\"\"POGRAMMING AASAN HAI . WE are going to learn this paragraph printing \n we are implementing all the logics by ourself. the aim here is to buld our \"3 BHK\" house with the \n help of \'Python programming'\. We have total of \\100 ft * 100 ft /, to complete the house.\"\"\"")

logger.info("\"\"\"POGRAMMING AASAN HAI . WE are going to learn this paragraph printing \n we are implementing all the logics by ourself. the aim here is to buld our \"3 BHK\" house with the \n help of \'Python programming'\. We have total of \\100 ft * 100 ft /, to complete the house.\"\"\"")
