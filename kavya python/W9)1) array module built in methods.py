#W9)1)
import array
arr1 = array.array('i',[1,2,3,4,5])
print('Elements of array are:')
for i in arr1:
    print(i,end = ' ')
#methods of array module
arr1.append(6)
arr1.append(2)
print('\nArray elements after append operation:')
for i in arr1:
    print(i,end = ' ')
print("\nNo. of occurrences of element 2 :",arr1.count(2))
print('\nIndex of element 5:',arr1.index(5))
print('\nElement removed from array:',arr1.pop(3))
print('\nArray elements after remove operation:')
for i in arr1:
    print(i,end = ' ')
arr1.reverse()
print('\nArray elements after reverse operation:')
for i in arr1:
    print(i,end = ' ')