num=[x for x in range(0,11)]
print(num)


numbers=[x for x in range(0,11) if x%2==0 ]
print(numbers)


words =["apple","orange","mango"]
x=[len(word) for word in words]
print(x)

sentence ="my name is tharun"
words=sentence.split()
word_vowels_counts=[sum(1 for char in word if char.lower()in "aeiou")for word in words]
print(word_vowels_counts)