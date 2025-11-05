tuple1=(1,2,3,4,3,2,3,4,3,2,5,9)
res=tuple1.count(3)
res=tuple1.index(3)
res=tuple1.index(3,4,8) # return index of 3 in the range of 4 to 8
print(res)

# convert tuple to list
my_list=list(tuple1)
print(my_list)