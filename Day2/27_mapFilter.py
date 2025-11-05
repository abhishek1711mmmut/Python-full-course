from functools import reduce

l=[1,2,3,4,5]

# traditional way
def cube(x):
    return x*x*x

'''
newL=[]
for i in l:
    newL.append(cube(i))
print(newL)
'''


# Map
newL=list(map(cube, l))
print(l)



# Filter
def filter_function(x):
    return x>3

newnewL=list(filter(filter_function, l))
print(newnewL)



# Reduce
def sum(x,y):
    return x+y

tsum=reduce(sum, l)
print(tsum)