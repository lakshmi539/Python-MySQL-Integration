import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="C@rp3nt3r"
)
mycursor=connection.cursor()
mycursor.execute("SHOW DATABASES")
data=mycursor.fetchall()
for db in data:
    print(db)