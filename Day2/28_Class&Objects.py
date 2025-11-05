class Person:
    name="Lucky"
    occupation="software developer"
    netWorth=10
    def info(self):
        print(f"{self.name} is an {self.occupation}")


a=Person()
b=Person()
c=Person()

a.name="Abhishek"
a.occupation="SDE"

a.info()


# the 1st argument in constructor is current object which is by default pass