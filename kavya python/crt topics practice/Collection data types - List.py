#List:
#Example
fruits = ['apple','banana','mango']
print(fruits)

#Adding an element.
fruits.append('orange')
print(fruits)

#Remove an element from the list.
fruits = ['apple','banana','mango','grapes']
fruits.remove('banana')
print(fruits)

#Changing an element.
fruits[1] = 'grapes'
print(fruits)

#Access elements from a list.
fruits = ['apple','banana','mango','grapes','orange']
print(fruits[0])
print(fruits[-1])

#Sort the list.
numbers = [5,2,9,1,7]
numbers.sort()
print(numbers)

#contains , not contains.
chocolates = ['kitkat','diarymilk','munch']
if 'munch' in chocolates:
    print("munch is in chocolates")
else:
    print("munch is not in chocolates")
