n=input("enter the string:")
def palindrome(n):
    rev=n[::-1]
    if rev==n:
        print("it is a palindrome")
    else:
        print("it is not a palindrome")
palindrome(n)