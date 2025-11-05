f=open('myfile.txt', 'r')
i=0
# while True:
#     i=i+1
line=f.readline()
print(line)
line=f.readline() # it read next time every time
print(line)

f=open('myfile.txt', 'w')
lines=['line\n', 'line2\n', 'line3\n']
f.writelines(lines)
f.close()