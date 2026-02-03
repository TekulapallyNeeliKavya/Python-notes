#W6)3)
#Checking wheather key existrs in a dictionary
my_dict = {"name":"kavya","branch":"csm","college":"mrcet"}
print(my_dict)
key = input("Enter a key:")
if(key in my_dict):
    print(f"key found! value = {my_dict[key]}")
else:
    print("not found key in my_dict")
    value = input("Enter a value:")
    my_dict[key] = value
    print("key added successfully")
    print("updated dict:",my_dict)
