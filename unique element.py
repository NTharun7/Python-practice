list1=[1,3,6,77,6,4,2,8,3,2,3,9]
unique_element=[]
for i in list1:
    if i not in unique_element:
        unique_element.append(i)
print(unique_element)