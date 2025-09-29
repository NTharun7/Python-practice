# Set creation + automatic de-duplication
s1 = {1, 2, 2, 3, 3, 3}
print( s1, "len:", len(s1))



# add(), remove(), discard()


s2 = {1, 2, 3}
s2.add(4) 
print(s2)       
s2.remove(2) 
print(s2)    
s2.discard(99)  
print(s2)


#union and intersection
a = {1, 2, 3}
b = {3, 4, 5}
print("union:", a | b) 
print("inter:", a & b)  

print(" union:", a.union(b)) 
print(" inter:", a.intersection(b)) 


#  Difference and Symmetric Difference

print(" diff  :", a - b)
print(" symdiff:", a ^ b)  

# Subset, Superset, Disjoint
small = {1, 2}
big = {1, 2, 3}
other = {7, 8}
print("subset :", small <= big)          # True
print(" superset:", big >= small)         # True
print("disjoint:", big.isdisjoint(other))# True

# pop() and clear()

s3 = {11, 20, 30}
popped = s3.pop()   
print(" popped:", popped, "remaining:", s3)  # element order not guaranteed
s3.clear()
print(" cleared:", s3)





