dic={
    344:"Abhishek",
    43:"Lucky",
    67:"Shivam"
}

print(dic[344])

print(dic)

info={'name':'Abhishek', "age":23,'eligible':True}
print(info)
print(info['name']) # through error if not found
print(info.get('name')) # return "none" if not found

print(info.keys())
print(info.values())

for key in info.keys():
    print(f"The value corresponding to the {key} is {info[key]}")


print(info.items())
for key,value in info.items():
    print(f"The value corresponding to the {key} is {value}")