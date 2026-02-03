#Example:Create integer array.
import array
numbers = array.array('i',[1,2,3,4,5])
print(numbers)

#Example:Create float array.
floats = array.array('f',[1.1,2.2,3.3])
print(floats)

##Operations on arrays:
#1.Accessing Elements(indexing).
nums = array.array('i',[10,20,30])
print(nums[0])
print(nums[2])

#2.Slicing arrays.
nums = array.array('i',[10,20,30,40,50])
print(nums[1:4])
print(nums[:3])
print(nums[::-1])

#3.Adding Elements.
nums = array.array('i',[1,2,3])
nums.append(4)
print(nums)

#Insrt at specific index:
nums = array.array('i',[1,2,3])
nums.insert(1,10)
print(nums)

#Removing elements:
nums = array.array('i',[1,10,2,3])
nums.remove(10)
print(nums)

#Remove elements by indexing:
nums = array.array('i',[1,2,3])
del nums[0]
print(nums)

#Basic operations of arrays:
nums = array.array('i',[1,2,3,4])
print(len(nums))
print(sum(nums))
print(max(nums))
print(min(nums))

#Problems:
#1.Create an array and print the first and last element.
nums = array.array('i',[1,2,3,4,5,6,7,8,9])
print(f"The first element is : {nums[0]}")
print(f"The last element is : {nums[-1]}")

#2.Print elements from index 2 to 5.
nums = array.array('i',[1,3,5,7,9,2,4,6,8,0])
print(nums[2:5])

#3.Slice with negative indexing.
nums = array.array('i',[12,34,56,78,90,23,53])
print(nums[-5:-1])

#4.print every second element of the array starting from the begginning.
nums = array.array('i',[1,2,3,4,5,6,7,8,9])
print(nums[1::2])

#5.Slice the first 4 elements and calculate the sum.
nums = array.array('i',[5,10,15,20,25,30])
nums = nums[:4]
print(nums)
sum = 0
for i in nums:
    sum += i
print(sum)

#6.Reverse array.
nums = array.array('i',[1,2,3,4,5,6])
print(nums[::-1])


































































