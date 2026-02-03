#for loop:
num = int(input("Enter a number:"))
count = 0
for i in range (1,num+1):
    if num%i == 0:
        count+=1
if count==2:
    print(f"\n{num} is a prime number ")
else:
    print(f"\n{num} is not a prime number")

#while loop:
num = int(input("Enter a number:"))
count = 0
i = 1
while i <=num:
    if num %i == 0:
        count +=1
    i +=1    
if count == 2:
    print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")
