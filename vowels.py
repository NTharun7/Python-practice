n=input("enter the string:")

def count_vowels(n):
    vowels="aeiouAEIOU"
    count=0
    for i in n:
        if i in vowels:
            count= count+1
    return count
vowels_count=count_vowels(n)
print(vowels_count)