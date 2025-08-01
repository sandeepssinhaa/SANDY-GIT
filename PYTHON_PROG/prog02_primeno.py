# Natural number >1
# any number has only 2 factor, that is 1 and itself
# 19 is a prime nubmer that is 1 and 19
# 28 is not prime number that is it has factor 1 2 4 7


num=int(input("ENTER THE NUBMER TO CHECK IF IT IS PRIME OR NOT :"))
def new_func():
    count=0
    return count

count = new_func()

if num>1:
    for i in range(1, num +1):
        if (num%i) == 0:
            count = count + 1
            # print("Num is : ",num, "count is: ", count, "Value of i is: ", i)
          

    if count == 2:
            print("THE NUBMER IS PRIME")
    else:
            print("THE NUMBER IS NOT PRIME")