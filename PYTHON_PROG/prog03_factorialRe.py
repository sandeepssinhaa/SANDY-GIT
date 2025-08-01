# how to find the factorial of a number
# suppose num=5 then 1*2*3*4*5=120

def factorial (n):
    # if (n == 0 or n == 1):
    #     return 1
    # else:
    #     return n * factorial ( n - 1)
    # Instead of above code just write single line code as below
    print(n)
    return 1 if (n==0 or n==1) else n*factorial(n-1)
num = int(input("ENTER THE NUMBER TO CALCULATE FACTORIAL  :"))
print("Factorial of  ", num, "is :", factorial(num))