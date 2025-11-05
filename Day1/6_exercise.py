from time import localtime

curr_hr=localtime().tm_hour

"""
curr_hr=int(input("Enter hour: "))
print(curr_hr)
"""

if(curr_hr>=0 and curr_hr<12):
    print("Good Morning")
elif(curr_hr<17):
    print("Good Afternoon")
else:
    print("Good Evening")

print("Have a nice day!")

# from time import gmtime, strftime
# print(strftime("%a, %d %b %Y %H:%M:%S +0000", gmtime()))