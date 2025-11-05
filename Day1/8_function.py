def isGreater(a, b):
    if a > b:
        print("First number is greater")
    else:
        print("Second number is greater or equal")


def isLesser(a, b):
    pass  # user will come later and finish this function


# user defined functions are created using def keywords

a, b = 6, 7
isGreater(a, b)

isLesser(a, b)


def average(*numbers): # parameters are received as tuples
    sum = 0
    print(type(numbers))
    for i in numbers:
        sum += i
    print("Avg is: ", sum / len(numbers))


average(4, 5, 6, 7)

def name(**name):  # parameters are recievd as dict (key value pairs)
    print(type(name))
    print("Hello,",name["fname"], name["mname"], name["lname"])

name(mname="bahadur",lname="shastri", fname="Lal")