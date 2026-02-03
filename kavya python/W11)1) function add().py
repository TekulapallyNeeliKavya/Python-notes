#W11)1)
#function without parameters and without return type
def add() :
    n1 = int(input("Enter first number:"))
    n2 = int(input("Enter second number:"))
    print('Sum:',n1 +n2)
add()

#function with parameters and without return type
def add(a,b):
    print('Sum:',a+b)
n1 = int(input("Enter first number:"))
n2 = int(input("Enter second number:"))
add(n1,n2)

#function without parameters and with return type
def add() :
    n1 = int(input("Enter first number:"))
    n2 = int(input("Enter second number:"))
    return n1+n2
print('Sum:',add())

#function with parameters and with return type
def add(a,b):
    return a+b
n1 = int(input("Enter first number:"))
n2 = int(input("Enter second number:"))
print('Sum',add(n1,n2))



