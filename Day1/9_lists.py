# list are mutable

marks=[9,8,9,7,8,True,"Abhishek",9,8,6,5,4]

print(marks)

print(marks[-3]) # negative index
print(marks[len(marks)-3])  # positive index
print(marks[7-3])


# check element present in list or not
if 8 in marks:
    print("Yes")
else:
    print("No")

#same thing apply for string
if "Abh" in "Abhishek":
    print("Yes")
else:
    print("No")

print(marks[1:4])

print(marks[1:8:2])  # 2 is here jump index and 3 is the ending index

lst=[i*i for i in range(10)]
print(lst)

lst=[i*i for i in range(10) if i%2==0]
print(lst)