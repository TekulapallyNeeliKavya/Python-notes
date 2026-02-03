n = int(input("Enter a number:"))
# for i in range (n) :
#     for j in range (n):
#         print("*",end = " ")
#     print()

# for i in range (1,n+1):
#     for j in range (1,i+1):
#         print("*",end = " ")
#     print()

# for i in range (1,n+1):
#     for j in range (1,i+1):
#         print(j,end = " ")
#     print()

# for i in range (1,n+1):
#     for j in range (1,i+1):
#         print(i,end = " ")
#     print()

for i in range (n):
    for j in range (n-i):
        print("*",end = " ")
    print()

for i in range (n):
     for j in range (1,n-i+1):
         print(j,end = " ")
     print()