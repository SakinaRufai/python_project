import sqlite3
conn=sqlite3.connect("database.db")
cursor=conn.cursor()

cursor.execute("SELECT * FROM users")
records=cursor.fetchall()

print("All Records")
for i in records:
    print(i)

conn.commit()
conn.close()
