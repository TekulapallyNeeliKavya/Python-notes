#W14)1)
try :
    a = int(input("Enter Numerator:"))
    b = int(input("Enter Denominator:"))
    result = a/b

except ZeroDivisionError :
    print('Denominator cannot be zero.....try again!!!')
else:
    print('Result :', result)
finally :
    print('----END----')


#W14)2)
try :
    x = int("str") #value error
    int = 1/x    
    print(x)

except ValueError :
    print("Invalid type conversion ")
except ZeroDivisionError :
    print("Zero has no inversion")
finally :
    print("Demo of multiple except block with a try block")


#W14)3)
#Type Error
data = [1,2,3]
try :
    print(data[5])
except IndexError:
    print("Index out of range")
finally:
    print("Check the list size")

#Value error
x = float("Hai")
print(x)