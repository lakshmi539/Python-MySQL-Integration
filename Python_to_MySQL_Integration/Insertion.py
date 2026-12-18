import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="C@rp3nt3r",
    database="aug2026"
)

mycursor = connection.cursor()
datas="""
        INSERT INTO Person1 (Id, Name, Place, Designation, Company, Mobile) VALUES
        (1, "Anjana", "Kakkanadu", "Python Developer", "TCS", "8694739479"),
        (2, "Adithya", "Aluva", "Backend Developer", "TCS", "8989789836"),
        (3, "Aswin", "Kadavanthra", "Frontend Developer", "Infosys", "8976958443")
    """
mycursor.execute(datas)
connection.commit()
mycursor.execute("SELECT * FROM Person1")
details=mycursor.fetchall()
for i in details:
    print(i)
connection.close()

