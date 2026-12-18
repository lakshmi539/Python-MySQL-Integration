import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="C@rp3nt3r",
    database="aug2026"
)
mycursor=connection.cursor()
mycursor.execute("SHOW DATABASES")
tables=mycursor.fetchall()
for t in tables:
    print(t)
connection.close()