# How To Remove Nth occurrence of the word from a List
my_list=["hello","how","hello","hello","hello"]

# my_word=input("Enter the word to remove occuring 2nd time   :")
word="hello"
n=3
count=0
for i in range(0, len(my_list)):
    print(my_list,len(my_list))
    if(my_list[i]== word):
        print(my_list,len(my_list)-1)
        count=count+1
        print(count)
        if (count==n):
            print(my_list[i])
            del my_list[i]
print("My updated list is :",my_list)
    