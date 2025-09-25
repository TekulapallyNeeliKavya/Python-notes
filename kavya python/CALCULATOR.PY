num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))
operator = input("Enter an operator:")
if operator == "+":
    sol = num1+num2
elif operator == "-":
    sol = num1-num2
elif operator == "*":
    sol = num1*num2
elif operator == "/":
    sol = num1/num2
else:
    sol = "not valid"

print(f"\n Your answer is :{sol}")
