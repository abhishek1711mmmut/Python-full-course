class Employeee:
    def __init__(self, name, id):
        self.name=name
        self.id=id

class Programmer(Employeee):
    def __init__(self, name, id, lang):
        super().__init__(name, id)
        self.lang=lang

lucky=Programmer("Lucky", 432, "Python")
print(lucky.name)
print(lucky.id)
print(lucky.lang)