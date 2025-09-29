string1=input("enter the string:")
string2=input("enter the string:")
if len(string1) != len(string2):
    print("the strings are not rotations of each other")
else:
    if string1 in (string2+string2):
        print("yes,one string is rotation of other")
    else:
        print("no,the strings are not rotation of each other")