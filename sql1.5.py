#deleting a record from the table
import sqlite3
conn=sqlite3.connect("Company.db")
cursor=conn.cursor()

cursor.execute("DELETE FROM staff WHERE id=3")

conn.commit()
conn.close()
print("Staff record successfully deleted!.")