import sqlite3
conn=sqlite3.connect("database.db")
cursor=conn.cursor()

cursor.execute('''
            UPDATE users
            SET name=?,age=?
            WHERE ID=?
            ''',("Ade",24,2))