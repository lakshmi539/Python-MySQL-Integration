class Library:
    library=[]
    def add_book(self):
        book_id=int(input("Enter book ID:"))
        book_title=input("Enter book title:")
        author=input("Enter author name:")
        price=float(input("Enter price:"))
        category=input("Enter category:")
        lib={
            "Book_ID":book_id,
            "Title":book_title,
            "Author":author,
            "Price":price,
            "Category":category
        }
        self.library.append(lib)

    def book_details(self):
        if not self.library:
            print("Library empty")
        else:
            for i in self.library:
                print(i)
    def update_book(self):
        id=int(input("Enter Book ID:"))
        for i in self.library:
            if id==i["Book_ID"]:
                i["Title"] = input("Enter Book title:")
                i["Author"] = input("Enter Author name:")
                i["Price"] = float(input("Enter Book price:"))
                i["Category"] = input("Enter Book category:")
                print("Updated Successfully")
                return
        print("Book Not found!")
    def delete_book(self):
        id = int(input("Enter Book ID:"))
        for i in self.library:
            if id == i["Book_ID"]:
                self.library.remove(i)
                print("Removed Successfully")
                return
        print("Book Not found!")
l=Library()
while True:
    print("______Library Management System______")
    print("1.Add Book")
    print("2.Book Details")
    print("3.Update Book")
    print("4.Delete Book")

    choice=int(input("Enter your choice:"))
    if choice==1:
        l.add_book()
    elif choice==2:
        l.book_details()
    elif choice==3:
        l.update_book()
    elif choice==4:
        l.delete_book()
    elif choice==5:
        break
    else:
        print("Invalid choice!")