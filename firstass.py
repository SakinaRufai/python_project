student_id = (1001),

name = input("Enter student name:")
course = input("Enter course:")

student_record ={
    "ID":student_id[0],
    "Name":name,
    "Course":course
}

students = []
students.append(student_record)

courses = set()
courses.add(course)

print("\n--Student Records--")
for student in students:
    print(f"ID: {student['ID']}")
    print(f"Name: {student['Name']}")
    print(f"Course: {student['Course']}")
    print()

    print("Registered Courses:")
    for c in courses:
        print(c)