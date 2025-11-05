# def double(x):
#     return x*2


double = lambda x:x*2
cube=lambda x :x*x*x
avg=lambda x,y,z:(x+y+z)/3

print(double(5))
print(cube(5))
print(avg(5,6,7))

def apply(fx, value):
    return 6+ fx(value)

print(apply(lambda x:x*x, 9))
