# how to find the factorial of a number
# suppose num=5 then 1*2*3*4*5=120

factorial=1
num= int(input("ENTER THE NUMBER TO CALCULATE FACTORIAL  :"))

if num<0:
    print("Factorial does not exist for negative numbers")
elif num == 0:
    print("THE FACTORIAL OF 0 IS 1")
else:
    for i in range(1, num + 1):
        factorial = factorial * i
        print("Factorial value is :",factorial, "Value of i is :",i)
      
    print("The factorial of the ", num, "is  :", factorial)
