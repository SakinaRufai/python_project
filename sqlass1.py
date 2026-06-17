#creating table
import sqlite3
conn=sqlite3.connect("Company.db")
cursor=conn.cursor()

cursor.execute('''
         CREATE TABLE IF NOT EXISTS staff(
               id INTEGER PRIMARY KEY,
               name TEXT,
               salary REAL
               )
               ''')
conn.commit()
conn.close()
print("Database and table created successfully.")