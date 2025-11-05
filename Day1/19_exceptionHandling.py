# a=input("ENter any number:")
# print(f"Multiplication table of {a} is: ")
# try:
#     for i in range(1,11):
#         print(f"{int(a)} x {i} = {int(a)*i}")
# except:
#     print("Invalid input")

# print("End of program")

try:
    num=int(input("Enter any number:"))
    a=[5,6,4]
    print(a[num])
except ValueError:
    print("Number entered is not an integer")
except IndexError:
    print("Invalid index")
finally:
    print("I'm always executed")

#  raising custom error
a=int(input("ENter any value bw 5 and 9: "))
if(a<5 or a>9):
    raise ValueError("Value should between 5 and 9")