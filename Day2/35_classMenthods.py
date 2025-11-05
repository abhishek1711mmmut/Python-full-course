class Employee:
    company="Apple"
    def show(self):
        print(f"The name is {self.name} and company is {self.company}")

    @classmethod
    def changeCompany(cls, newCompany):
            cls.company=newCompany

# classsmethod pass the first argument as class. without it, the 1st argument is instance/current object

e1=Employee()
e1.name="Abhishek"
e1.show()
e1.changeCompany("Tesla")
e1.show()
print(Employee.company)