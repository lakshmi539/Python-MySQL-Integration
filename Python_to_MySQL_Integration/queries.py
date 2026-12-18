import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="C@rp3nt3r",
    database="aug2026"
)

mycursor = connection.cursor()

mycursor.execute("SELECT * FROM Person1")
details=mycursor.fetchall()
for i in details:
    print(i)
print("_______________")
mycursor.execute("SELECT * FROM Person1 where id=1")
details = mycursor.fetchone()
for i in details:
    print(i)
print("___________________")
mycursor.execute("SELECT * FROM Person1 where Company='TCS'")
details = mycursor.fetchall()
for i in details:
    print(i)
print("_________________")
mycursor.execute("SELECT * FROM Person1 where Place='Aluva'")
d=mycursor.fetchone()
print(d)
connection.close()

