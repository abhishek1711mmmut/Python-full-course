f=open('myfile.txt','w')
f.write("Hi, you are awesome man!")
f.close()
f=open('myfile.txt','r')
text=f.read()
f.close()
print(text)

with open('myfile.txt','a') as f:
    f.write("Hey, I'm inside write mode")