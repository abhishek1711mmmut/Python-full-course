lst=[45,5,3,5,67,4,10]
print(lst)

lst.append(99)
lst.sort()
lst.sort(reverse=True)
print(lst)
print(lst.index(3)) # gives the index of first occurance of 1
print(lst.count(5))
print(lst)

mst =lst # by reference copy
nst=lst.copy() # by value copy

print(lst)
lst.insert(0,101)       # insert 101 at index 0
print(lst)

# lst.extend(mst)
kst=lst+mst
print(lst)
