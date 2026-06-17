#inserting records to staff table
import sqlite3
conn=sqlite3.connect("Company.db")
cursor=conn.cursor()

cursor.execute("INSERT INTO staff VALUES(1, 'Aisha', 100000)")
cursor.execute("INSERT INTO staff VALUES(2, 'Garba', 750000)")
cursor.execute("INSERT INTO staff VALUES(3, 'Isa', 250000)")


conn.commit()
conn.close()
print("Records inserted successfully!.")