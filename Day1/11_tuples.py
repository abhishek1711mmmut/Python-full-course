# tuples are unchangeable after creation -> immutable

tup=(1,2,3,4,5,6,7,8,9)
print(type(tup), tup)

tup2=(1)
print(type(tup2), tup2) # it will give type int, so always add comma after single element
tup3=(1,)
print(type(tup3), tup3)