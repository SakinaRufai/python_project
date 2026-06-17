with open("names.txt","r") as file:
    for line in file:
        if "FirstName" in line:
         print(line.split(":")[1].strip())