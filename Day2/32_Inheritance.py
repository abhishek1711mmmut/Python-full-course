class Employee:
    def __init__(self, name, id):
        self.name=name
        self.id=id

    def showDetails(self):
        print(f"The detail of employee: {self.name, self.id}")

class Programmer(Employee):
    def showLanguage(self):
        print(f"The default language is python")

e1=Employee("Abhishek",423)
e1.showDetails()

e2=Programmer("Lucky",423)
e2.showDetails()
e2.showLanguage()