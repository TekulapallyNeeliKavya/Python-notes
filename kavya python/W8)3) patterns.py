#W8)2)
#1
#1 2
#1 2 3 
rows = 3
#Outer loop for value increment
for i in range (rows + 1):
    #Nested loop for columnsize increase upto row numbers
    for j in range(i):
        #display number
        print(i,end = ' ')
    #new line after each row
    print(" ")
#1
#2 2
#3 3 3
rows = 3
for i in range (rows+1):
    for j in range (i) :
        print(i,end = ' ')
    print()
#     *
#   *   *
# *   *   *
n=3
for i in range (1,n+1):
    #Print spaces
    print(" "*(n-i),end = " ")
    #Print starts seperated by a space
    print("* " * i)