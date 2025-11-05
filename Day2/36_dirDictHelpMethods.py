# dir method

x=[1,2,3]
print(dir(x))
print(x.__add__)



# dict method
class Person:
    def __init__(self, name, age):
        self.name=name
        self.age=age
        self.version=8

p=Person("Abhishek", 23)
print(p.__dict__) # return all attributes in dictionary format


# help methods
print(help(Person))