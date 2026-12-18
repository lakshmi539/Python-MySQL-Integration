import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="C@rp3nt3r",
    database="aug2026"
)

mycursor = connection.cursor()
query= """
        create table Person1(id int primary key,Name varchar(20),Place varchar(30),
        Designation varchar(20),Company varchar(30),Mobile varchar(15))
"""
mycursor.execute(query)
connection.close()
mycursor.execute("""insert into Person1(id,Name,Place,Designation,Company,Mobile) values(121,"Anusree","Aluva","Manager","TCS",8790967859)""")
print("_____Values Inserted_____")

