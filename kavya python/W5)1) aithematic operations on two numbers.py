#W5)1)
n1 = int(input("Enter first number :"))
n2 = int(input("Enter second number :"))
print('1.Addition')
print('2.Subtraction')
print('3.Multiplication')
print('4.Division')
print('5.Floor Division')
print('6.Remainder')
print('7.Power')
ch = int(input('Enter choice :'))
if ch == 1:
    print('Addition :',n1 + n2)
elif ch == 2:
    print('Subtraction :', n1 - n2)
elif ch == 3:
    print('Multiplication :', n1 *n2)
elif ch == 4:
    print('Division : ', n1 / n2)
elif ch == 5:
    print('Floor Division :', n1 // n2)
elif ch == 6:
    print('Remainder :', n1 % n2)
elif ch == 7:
    print('Power :', n1 ** n2)