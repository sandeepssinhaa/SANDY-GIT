from loguru import logger

length_land=float(input("Please enter the Lenth of the land= "))
width_land=input("Please enter the breadth of the land= ")

logger.info(f"{type(length_land)} {type(width_land)}")

# using abs() that is absolute if the result id negative then it will take care
area_land= abs(length_land*float(width_land))
perimeter_land= 2 * (length_land + float(width_land))

logger.info(f"Total area of the land is {area_land}  sq feet")
logger.info(f"Total Perimeter of the land is {perimeter_land} feet ")

if (area_land < 2000):
    logger.info(f"YOUR AREA IS NOT SUFFICIENT TO BUILD 3 BHK")
    if area_land>1500:
        logger.info(f"You can build 2 BHK")
    else:
        logger.info(f"YOUR LAND IS NOT HAVING ENOUGH SPACE")

elif area_land>5000:
    logger.info(f"YOU CAN BUILD TWO 3BHK HOUSE ")
else:
    logger.info(f"YOU CAN EASILY BUILD 3BHK BIG HOME")
# a="sandeep"
# print(int(a))
# we will get error as invalid literal for int() with base 10: 'sandeep', means it will not convert string to int