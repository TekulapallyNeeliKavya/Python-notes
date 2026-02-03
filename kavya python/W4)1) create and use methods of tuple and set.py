#W4)1)
tup = (1,2,3,4,5,'a','bb','c','xyz',3,2)
print("Items in a tuple.")
for i in tup:
    print(i,end = " ")
print("\n Length of tuple.",len(tup))
i = int(input("enter a value "))
print(i in tup)
print('Occurrence of item 3:',tup.count(3))
print("Index of item 'xyz' :", tup.index('xyz'))


# @param x: int
# @return: string
