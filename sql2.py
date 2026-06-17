import sqlite3
name=str(input("Enter name:"))
age=int(input("Enter age:"))
conn=sqlite3.connect("database.db")
cursor=conn.cursor()

cursor.execute("INSERT INTO USERS(name,age) VALUES(?,?)",(name,age))

conn.commit()
conn.close()
print("Details Inserted")
