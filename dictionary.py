# Create & Access
person = {"name": "charan", "age":60 }
print( person["name"], person["age"]) 

#  Add & Modify
person["city"] = "bombay"   
person["age"] = 31        
print( person) 


email = person.get("email", "5")
print( email)

#pop
person.pop("age")
print(person)

#merge dictionaries

person.update({"class":10})
print(person)

# keys,values
k=person.keys()
print(k)
v=person.values()
print(v)
#set default values
profile = {"name": "venu","age":34}
existing = profile.setdefault("country", "India")
print(profile)
