name="Abhishek"
friend="Shivam"
st='''Hello, I am a good software developer
and I love coding
I'm proficient in java and mern stack
'''
print(st)

# print(name[0])
# print(name[1])

# for char in name: 
#     print(char)

# for char in st:
#     print(char)

a="!!!lucky!!!! !!!!lucky!!!!"
print(len(a))
print(a.upper())
print(a.lower())
print(a.rstrip(' '))
print(a.replace("lucky", "abhishek"))
print(a.split(" "))  # returns list of splited items 

str1="Welcome to this journey"
print(len(str1))
print(str1.count("to"))
print(str1.find("too")) # return -1 if not found
# print(str1.index("too")) # through error

str2="welcome00"
print(str2.isalpha()) # check string is alpha or not