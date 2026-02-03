#W5)2)
#Largest of three numbers
num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))
num3 = float(input("Enter third number:"))
#Using if_elif_else statements.
if (num1>=num2) and (num1>=num3):
    largest = num1
elif (num2>=num1) and (num2>=num3):
    largest = num2
if (num3>=num1) and (num3>=num2):
    largest = num3
print("Largest : ", largest)