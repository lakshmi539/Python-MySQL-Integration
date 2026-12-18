from mysql import connector
from datetime import datetime

from Python_to_MySQL_Integration.Introduction import connection


class OnlineBookManagementSystem:
    def __init__(self):
        try:
            self.connection = connector.connect(
                host="localhost", user="root", password="C@rp3nt3r", database="bookdb"
            )
            print("Database connected successfully!")
        except Exception as e:
            print(e)
        print(connector.__file__)

    def get_object(self, book_id=None):
        try:
            self.cursor = self.connection.cursor()
            query = "select * from books where book_id=%s"
            values = (id,)
            self.cursor.execute(query, values)
            record = self.cursor.fetchone()
            if record:
                return record
            else:
                return None
        except Exception as e:
            print(e)

    def post(self, **kwargs):
        try:
            self.cursor = self.connection.cursor()
            query = """insert into books(book_id,title,author,category,price,stock) values (%s,%s,%s,%s,%s,%s)"""
            values = [v for v in kwargs.values()]
            self.cursor.execute(query, values)
            self.connection.commit()
            print("Data added successfully!")
        except Exception as e:
            print(e)

    def get(self):
        try:
            self.cursor = self.connection.cursor()
            query = "select * from books"
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            if record != None:
                for i in record:
                    print(i)
            else:
                print("Empty database!")
        except Exception as e:
            print(e)

    def retrieve(self, book_id=None):
        try:
            self.cursor = self.connection.cursor()
            record = self.get_object(book_id=book_id)
            if record != None:
                print(record)
            else:
                print("Book not found!")
        except Exception as e:
            print(e)

    def put(self, book_id=None, **kwargs):
        try:
            self.cursor = self.connection.cursor()
            record = self.get_object(book_id=book_id)
            if record != None:
                placeholder = ""
                for k in kwargs.keys():
                    placeholder += k + "=%s, "
                placeholder = placeholder.rstrip(", ")
                query = f"update books set {placeholder} where book_id=%s"
                values = [v for v in kwargs.values()]
                values.append(book_id)
                self.cursor.execute(query, values)
                self.connection.commit()
                print("Data updated successfully!")
        except Exception as e:
            print(e)

    def delete(self, book_id=None):
        try:
            self.cursor = self.connection.cursor()
            record = self.get_object(book_id=book_id)
            if record != None:
                query = "delete from books where book_id=%s"
                self.cursor.execute(query, (id,))
                print("Data deleted successfully!")
                self.connection.commit()
            else:
                print("Book not found!")
        except Exception as e:
            print(e)

    def price_below(self):
        try:
            self.cursor = self.connection.cursor()
            query = "select * from books where price<500"
            self.cursor.execute(query)
            record=self.cursor.fetchall()
            if record!= None:
                for i in record:
                    print(i)
            else:
                print("Not Available!")
        except Exception as e:
            print(e)

    def count_category(self):
        try:
            self.cursor=self.connection.cursor()
            query="select category,count(*) from books group by category"
            self.cursor.execute(query)
            record=self.cursor.fetchall()
            if record!=None:
                for i in record:
                    print(i)
            else:
                print("Not available")
        except Exception as e:
            print(e)

    def second_highest(self):
        try:
            self.cursor = self.connection.cursor()
            query="select distinct max(price) from books group by price "
            self.cursor.execute(query)
            record=self.cursor.fetchall()
            if record!=None:
                print(record)
            else:
                print("Not found")
        except Exception as e:
            print(e)
o = OnlineBookManagementSystem()
while True:
    print("Welcome to Online Book Management System")
    print("Please select an option")
    print("1. Get books")
    print("2. Add book")
    print("3. Delete book")
    print("4. Update book")
    print("5. Get a book")
    print("6. Book priced Below 500")
    print("7. Count Category")
    print("8. Second Highest Distinct book price")
    print("9. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        o.get()
    elif choice == 2:
        book_id=int(input("Enter book id:"))
        title=input("Enter book title:")
        author=input("Enter book author:")
        category=input("Enter book category:")
        price=float(input("Enter book price:"))
        stock=int(input("Enter book stock:"))
        o.post(book_id=book_id,title=title,author=author,category=category,price=price,stock=stock)
    elif choice == 3:
        id=int(input("Enter book id:"))
        o.delete(id)
    elif choice == 4:
        id = int(input("Enter book id:"))
        title=input("Enter book name:")
        author=input("Enter book author:")
        category=input("Enter book category:")
        price=float(input("Enter book price:"))
        stock=int(input("Enter book stock:"))
        o.put(id,title=title,author=author,category=category,price=price,stock=stock)
    elif choice == 5:
        id=int(input("Enter book id:"))
        o.retrieve(id)
    elif choice == 6:
        o.price_below()
    elif choice ==7:
        o.count_category()
    elif choice==8:
        o.second_highest()
    elif choice == 9:
        exit()
        break
    else:
        print("Invalid choice!")
connection.close()
