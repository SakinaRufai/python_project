#updating salary record
import sqlite3
conn=sqlite3.connect("Company.db")
cursor=conn.cursor()

cursor.execute("UPDATE staff SET salary=84000 WHERE id=1")

conn.commit()
conn.close()
print("Salary updated successfully!.")