marks=[43,65,76,86,66,54,44,53,54]

for index, mark in enumerate(marks):
    print(mark)
    if index==1:
        print("Awesome Abhishek")

print("\n\n")

for index, mark in enumerate(marks, start=1): # start the index from 1 instead of 0
    print(mark)
    if index==1:
        print("Awesome Abhishek")