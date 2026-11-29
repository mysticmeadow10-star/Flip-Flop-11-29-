#Write a program to check whether the given tuple - (1,2,3,3,2,1) is a palindrome or not. If it's a palindrome, then it is the same after being reversed.

t1 = (1,2,3,4,5,)
t2 = (1,2,3,3,2,1,)

if t1 == tuple(reversed(t1)):
    print("It is a palindrome")
else:
    print("It is not a palindrome")

if t2 == tuple(reversed(t2)):
    print("It is a palindrome")
else:
    print("It is not a palindrome")
    