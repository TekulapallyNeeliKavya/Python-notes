#even and positive
num = int(input("Enter a number:"))
if (num>0) & (num%2 == 0):
    print(f"{num} is an even and positive number")
elif (num>0) | (num%2 == 0) :
    print(f"{num} is either even or positive number")
else:
    print(f"{num} is neither even nor positive number")
    
