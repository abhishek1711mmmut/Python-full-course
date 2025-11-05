class Person:
    def __init__(self, name, occ):
        print("Hey, I'm insde constructor")
        self.name=name
        self.occ=occ

    def info(self):
        print("f{self.name} is an {self.occ}")

a=Person("Abhishek", "SDE")
b=Person("Avila","HR")