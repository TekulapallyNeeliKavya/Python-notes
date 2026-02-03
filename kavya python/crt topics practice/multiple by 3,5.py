num = int(input("Enter a number:"))
if num%3 == 0:
    if num%5 == 0:
        print(f"\n {num}is a multiple of both 3 and 5")
    else :
        print(f"\n {num}is a multiple of 3")
        print(f"\n and {num}is not a multiple of 5")
else :
    print(f"\n {num}is a multiple of 5")
    print(f"\n and {num}is not a multiple of 3")




