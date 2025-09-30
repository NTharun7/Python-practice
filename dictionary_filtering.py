d1={"a":1,"b":3,"c":4}
d2={"b":1,"d":3,"e":4}
merged_dict = {**d1,**d2}
for key,value in d1.items():
    if key in d2:
        merged_dict[key]=[value,d2[key]]
print(merged_dict)