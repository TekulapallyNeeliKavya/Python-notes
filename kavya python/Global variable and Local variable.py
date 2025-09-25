#Global variable.
x = 100
def func():
    #Local variable.
    y = 50
    print("Inside function, x=",x)
    print("Inside function,y = ",y)
func()
print("Outside function,x = ",x)
print(y)
