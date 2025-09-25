num = int(input("Enter a number:"))
count = 0
if num >100 and num<=500:
    for i in range (1,num+1):
        if num%i == 0:
            count+=1
    if count==2:
        print(f"\n {num} is a prime number between 100 to 500.")
    else:
        print(f"\n {num} is not a prime number between 100 to 500.")
else :
    print(f"{num} is not a number from 100 to 500.")




num = int(input("Enter a number:"))
count = 0
i = 1
if num >100 and num<=500:
    while i <=num:
        if num %i == 0:
            count +=1
        i +=1    
    if count == 2:
        print(f"\n{num} is a prime number between 100 to 500.")
    else:
        print(f"\n{num} is not a prime number between 100 to 500.")
else :
    print(f"{num} is not a number from 100 to 500.")











