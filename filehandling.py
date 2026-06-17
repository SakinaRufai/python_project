file=open("today.py","x")
print(file.name)

file=open("today.py","a")
file.write("Hello,This is a line two")
print(file.name)
file.close()

with open("today.py","r") as file:
    print(file.read())