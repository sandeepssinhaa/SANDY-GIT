# Approach 1: Palindrome checking by reversing the string using for LOOP


str11=input("Enter the string to check if the String is Palindrome or not  :")
revstr1 = ""

for i in str11:
    revstr1 = i + revstr1

print("The original string is : ", str11)
print("The reverse string is : ", revstr1)

if revstr1==str11:
    print("The given string :",str11," is a Palindrome")
else:
    print("The given string :",str11," is NOT a Palindrome")
# how to sort a list

my_list= [3, 1, 2]
my_list.sort()
print(my_list)

# Approach 2: Palindrome checking by reversing the string using [::-1] OPERATOR

revstr2=str11[::-1]

print("The original string is : ", str11)
print("The reverse string is : ", revstr2)

if revstr2==str11:
    print("The given string :",str11," is a Palindrome")
else:
    print("The given string :",str11," is NOT a Palindrome")