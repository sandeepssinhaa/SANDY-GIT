from loguru import logger

labour_names= ["Ramu","Mahesh","Sourav","Pratik"]

logger.info(f"Fist element in the list is  {labour_names[0]}")
logger.info(f"LAST element in the list is  {labour_names[3]}")
# logger.info(f"Extra element in the list is  {labour_names[5]}")   Error: IndexError: list index out of range

labour_names.append("Raja")
logger.info(f"LAST element in the list is  {labour_names[4]}")
logger.info(f"Total element in the list is  {labour_names}")

# Raja added at the end with append method, if we need to add new element on the begining or at any location then we have to use insert method

labour_names.insert(0,"kiran")
labour_names.insert(3,"sudip")
logger.info(f"Total element in the list is  {labour_names}")

# Now need to add more element at a time then we have to use extend method
new_labours=["om","Tejas","Krishna"]
labour_names.extend(new_labours)
logger.info(f"Total element in the list is  {labour_names}")