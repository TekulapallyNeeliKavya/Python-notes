#W9)2)
import numpy as np

#Creating an array using Numpy
arr = np.array([10,20,30,40,50])
print("Original array: ")
print(arr)

#Perform operations
print("\nArray Operations: ")

#1.Addition
print("Add 5 to each elment:",arr + 5)

#2.Subtraction
print("Sutract 10 from each elment:",arr - 10)

#3.Multiplication
print("Multiply each elment by 2:",arr * 2)

#4.Divide
print("Divide each elment by 5:",arr / 5)

#5.Square of each element
print("Square of each elment:",arr ** 2)

#6.Sum,Mean,Max
print("Add 5 to each elment:",arr + 5)
print("\nSum of elements:",np.sum(arr))
print("Mean of elements:",np.mean(arr))
print("Max of elements:",np.max(arr))