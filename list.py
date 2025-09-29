nums = [10, 20, 30, 40, 50]
print( nums)
print(nums[0])
# Copy vs Alias
base = [1, 2, 3]
alias = base           
copy1 = base[:]         
base.append(99)         
print( "base:", base, "| alias:", alias, "| copy1:", copy1)


#Concatenation
list1=[1,2,3,4]
list2=[2,3,6,7]
print(list1+list2)


# Membership, index(), count()
fruits = ["apple", "banana", "cherry", "banana", "date"]
has_apple = "apple" in fruits
banana_count = fruits.count("banana")
banana_first_idx = fruits.index("banana")   
print( has_apple, banana_count, banana_first_idx)

#  append(), extend(), insert()

list = [10, 20]
list.append([30, 40])      
print("step1:", list)  
list = [10, 20]
list.extend([30, 40])     
print("step2:", list)  
list.insert(1, 15)         
print("step3:", list)  

# remove() and pop()
vals = [1, 2, 3, 2, 4]
vals.remove(2)          
last_item = vals.pop()  # pops last
idx1_item = vals.pop(1) # pops element at index 1
print(" vals,  popped:", last_item, idx1_item)