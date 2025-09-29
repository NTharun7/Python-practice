tup1=(1,2,3)
print(tup1)
#access tuples
print(tup1[1])


#update tuple
x=(1,2,3)
y=list(x)
y[1]=5
x=tuple(y)
print(y)

#unpack tuples
fruits=("apple","banana","cherry")
(green,yellow,red)= fruits
print(green)
print(yellow)
print(red)

# Membership & Length
fruits = ('apple', 'banana', 'cherry', 'banana', 'date')
has_apple = 'apple' in fruits
length = len(fruits)
print( has_apple, length)


#count
tuple2=(1,3,7,8,9,4,8,9,9,0,9)
x=tuple2.count(9)
print(x)