# How To Find Length of a String

# Approach 1: Using for loop

str="Welcome"
count=0

for i in str:
    count=count+1
print(count)

# Approach 2: Using while loop and slicing

while str[count:]:
    count=count + 1
print(count)

# Approach 3: built in function len()

print(len(str))

# Approach 4: using join and count

random_str="X"

print(random_str.join(str)) # WXeXlXcXoXmXe
print(random_str.join(str).count(random_str)) # 6
print(random_str.join(str).count(random_str)+1)