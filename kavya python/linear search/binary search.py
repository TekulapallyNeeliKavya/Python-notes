def binarysearch(arr,x):
    low = 0 
    high = len(arr)-1
    while low <= high:
        mid = (low + high)//2
        if arr[mid] == x:
            return mid
        elif arr[mid] <x :
            low = mid + 1
        else:
            high = mid -1
    return -1
arr = [1,2,3,4,10,20,30,40,50]
x = 60
result = binarysearch(arr,x)
if result != -1 :
    print(f"{x} target element is found at index positon {result}")
else:
    print(f"{x} not found in the array")
        