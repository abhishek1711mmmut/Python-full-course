def greet(fx):
    def mfx(*args, **kwargs):
        print("Good Morning")
        fx(*args,**kwargs)
        print("Thanks for using this function")
    return mfx

'''
*args -> way of recieving arguments as a tuple
**kwargs -> way of receiving arguments as dictionary
'''

@greet
def hello():
    print("Hello World!")

@greet
def add(a,b):
    print(a+b)

hello()
# greet(hello)()

add(2,3)

# common use is to add logging to the fuctions