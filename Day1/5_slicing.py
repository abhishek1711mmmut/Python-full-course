fruit="Mango"
mangoLen=len(fruit) # length of the string
print(mangoLen)

print(fruit[0:4]) # includes 0 but not 4
print(fruit[1:4]) # includes 1 but not 4

print(fruit[:5]) # python automatically treat it as 0:5
print(fruit[-3]) # it is treated as len(fruit)-3
print(len(fruit)-3)
print(fruit[-3:len(fruit)-1])
print(fruit[-1:])