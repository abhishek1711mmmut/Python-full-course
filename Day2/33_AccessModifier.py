class Employee:
    def __init__(self):
        self.__name="Abhishek"

a=Employee()
# print(a.__name) # give error, double underscore variable can't be directly accessed

print(a._Employee__name) # but can be accessed indirectly