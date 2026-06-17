#displaying records
import sqlite3
conn=sqlite3.connect("Company.db")
cursor=conn.cursor()

cursor.execute("SELECT * FROM staff")
print("---Staff Records---")

for row in cursor.fetchall():
    print(row)

conn.close()