import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="C@rp3nt3r",
    database="aug2026"
)
mycursor=connection.cursor()
mycursor.execute("select * from teacher")
tables=mycursor.fetchall()
for t in tables:
    print(t)

print("_______________________")
mycursor.execute("select * from teacher where T_id=121")
data=mycursor.fetchone()
print(data)

connection.close()
