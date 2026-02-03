num = int(input("Enter a number:"))
count = 0
if num<=30:
    for i in range (1,num+1):
        if num%i == 0:
            count+=1

    if count==2:
        print(f"\n{num} belongs to first 10 prime number")
    else:
        print(f"\n{num} is not a prime number")
else:
    print(f"\n{num} doent not belongs to first 10 prime number")
    
