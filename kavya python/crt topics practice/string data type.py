#Examples for string data types.

#Concatenation of two strings.
first_name = input("Enter first name :")
last_name = input("Enter last name :")
print("Full name :",first_name+""+last_name)

#String repetition.
print("Repeatd Name : ", first_name*3)

#String slicing.
print("Sliced name(first 2 char):",first_name [:2])

#String length.
print("Length of string : ", len(first_name))

#String conversation.
print("String to Upper case :",first_name.upper())
print("String to lower case :",first_name.lower())

#Swap case.
print("String swap case :",last_name.swapcase())
