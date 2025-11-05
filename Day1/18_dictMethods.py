# dict is ordered, set is unordered

ep1={122:45, 138:60, 198:90, 110:75}
ep2={290:60,232:68}
ep1.update(ep2)
print(ep1)

# ep1.clear()
# ep1.pop(122)
ep1.popitem() # remove last entry
print(ep1)

for i in range(5):
    print(i)

else:
    print("else will run only if all itr=eration of for loop willl be completed")