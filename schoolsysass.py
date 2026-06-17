print("Registration Form")
first_name=input("Enter Your FirstName:")
surname=input("Enter Your Surname:")
state=input("Enter Your State:")
LGA=input("Enter Your LGA:")
course=input("Enter Course Of Study:")

file=open("names.txt","a")

file.write("FirstName:" + first_name + "\n")
file.write("Surname:" + surname + "\n")
file.write("State:" + state + "\n")
file.write("LGA:" + LGA + "\n")
file.write("Course:" + course + "\n")
file.write("--------------\n")

file.close()
print("\nStudent Record Saved Succefully!\n")

choice=input("\nEnter 1 to view records:")
if choice=="1":

  file=open("names.txt","r")

content=file.read()

print("  Registered Students: ")
print(content)

file.close()



