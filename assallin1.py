import sqlite3
conn=sqlite3.connect("Company.db")
cursor=conn.cursor()

cursor.execute("DROP TABLE IF EXISTS staff")

cursor.execute('''
         CREATE TABLE IF NOT EXISTS staff(
               id INTEGER PRIMARY KEY,
               name TEXT,
               salary REAL
               )
               ''')
conn.commit()
print("Database and table created successfully.")

#insert records into staff table
cursor.execute("INSERT INTO staff VALUES(1, 'Aisha', 100000)")
cursor.execute("INSERT INTO staff VALUES(2, 'Garba', 750000)")
cursor.execute("INSERT INTO staff VALUES(3, 'Isa', 250000)")
conn.commit()

#display staffs
cursor.execute("SELECT * FROM staff")

for row in cursor.fetchall():
    print(row)
conn.commit()

#update record
cursor.execute("UPDATE staff SET salary=750000 WHERE id=2")
print("Salary updated successfully!.")
conn.commit()

#delete record
cursor.execute("DELETE FROM staff WHERE id=3")
print("Staff record successfully deleted!.")
conn.commit()

conn.close()
