#Function
def attendance():
    students=["Ahmad","Aisha","Maryam"]
    
    #For loop
    for student in students:
        present=input(f"Is {student} present? (Yes/No):")

        if present == "Yes":
            #Nested if
            if student:
                print(student,"is present.")
        else:
             print(student, "is absent.")

        #While loop
        count=1
        while count <=1:
            print("Attendance recorded for", student)
            count +=1

attendance()