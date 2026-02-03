#Airthematic operators:
num1 = int(input("Enter 1st number:"))
num2 = int(input("Enter 2nd number:"))
print(f"\nAddition : {num1+num2}")
print(f"\nSubtraction : {num1-num2}")
print(f"\nMultiplication : {num1*num2}")
print(f"\nDivision : {num1/num2}")

#comparision operatotrs:
a = 10
b = 5
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

#Bitwise operators:
#Examples:
a = 6
b = 3
print(a&b)
print(a|b)
print(a^b)
print(~a)
print(~b)
a = 7
b = 5
print(a&b)
print(a|b)
print(a^b)
print(~a)
print(~b)
print(a<<1)
print(a>>1)
print(b<<2)
print(b>>2)

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))

 #Bitwise AND.
bitwise_and = num1&num2

#Bitwise OR.
bitwise_or = num1|num2

#Bittwise XOR.
bitwise_xor = num1^num2

#Bitwise NOT.
bitwise_not_num1 = ~num1
bitwise_not_num2 = ~num2

#bitwise left shift.
left_shift = num1<<1

#Bitwise right shift.
right_shift = num2>>2

print(f"\n Bitwise OR of {num1} | {num2} = {bitwise_or}")
print(f"\n Bitwise XOR of {num1} ^ {num2} = {bitwise_xor}")
print(f"\n Bitwise NOT of {num1} = {bitwise_not_num1}")
print(f"\n Bitwise AND of {num1} & {num2} = {bitwise_and}")
print(f"\n Bitwise NOT of {num2} = {bitwise_not_num2}")
print(f"\n Bitwise LEFT SHIFT of {num1} << 1 = {left_shift}")
print(f"\n Bitwise RIGHT SHIFT of {num2} >> 2= {right_shift}")


#even and positive
num = int(input("Enter a number:"))
if (num>0) & (num%2 == 0):
    print(f"{num} is an even and positive number")
elif (num>0) | (num%2 == 0) :
    print(f"{num} is either even or positive number")
else:
    print(f"{num} is neither even nor positive number")
    
