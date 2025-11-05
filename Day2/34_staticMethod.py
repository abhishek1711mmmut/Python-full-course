class Math:
    def __init__(self, num):
        self.num=num
    
    def addToNum(self, n):
        self.num=self.num+n
        
    @staticmethod
    def add(a,b):
        return a+b
    
# we can create method isode class without self keyword using static method

a=Math(5)
print(a.num)
a.addToNum(6)
print(a.num)

result=Math.add(1,2)
print(result)