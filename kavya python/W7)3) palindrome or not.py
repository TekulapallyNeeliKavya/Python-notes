#W7)3)
#usingReverse string
a = input("Enter a name:")
if (a == a[::-1]):
    print(f"{a} is a palindrome")
else :
    print(f"{a} is not a palindrome")
#               OR
# using for loop
def is_palindrome(s):
    for i in range(len(s)//2):
        if (s[i] != s[-(1+i)]):
            return False
        else :
            return True
s = "radar"
print(is_palindrome(s))