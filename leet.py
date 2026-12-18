class Product:
    p=[]
    def add_product(self):
        product_id=input("enter product id")
        prodct_name=input("enter product name")
        category=input("enter category")
        price=input("enter price")
        quantity=input("enter quantity")
        prodcut={
            "id":product_id,
            "name":prodct_name,
            "category":category,
            "price":price,
            "quantity":quantity
        }
        self.p.append(prodcut)
        print("Product added successfully")
    def display_products(self):
        if not self.p:
            print("No products added")
        else:
            for i in self.p:
                print("ID:",i[id])
                print("Name:",i["name"])
                print("Category:",i["category"])
                print("Price:",i["price"])
                print("Quantity:",i["quantity"])
    def update_price(self):
        id=int(input("enter product id"))
        for i in self.p:
            if i["id"] == id:
                new=float(input("enter new price"))
                i["price"]=new
                print("updated price")
            else:
                print("invalid id")
    def update_quantity(self):
        id = int(input("enter product id"))
        for i in self.p:
            if i["id"] == id:
                new = float(input("enter new quantity"))
                i["quantity"] = new
                print("updated quantity")
            else:
                print("invalid id")
    def search_product(self):
        id = int(input("enter product id"))
        for i in self.p:
            if id==i["id"]:
                print("ID:",i["id"])
                print("Name:",i["name"])
                print("Category:",i["category"])
                print("Price:",i["price"])
                print("Quantity:",i["quantity"])
            else:
                print("invalid id")
p=Product()
while True:
    print("Product Management System")
    print("1. Add product")
    print("2. Display products")
    print("3. Update price")
    print("4. Update quantity")
    print("5. Search product")
    print("6. Exit")
    choice=int(input("Enter your choice"))
    if choice==1:
        p.add_product()
    elif choice==2:
        p.display_products()
    elif choice==3:
        p.update_price()
    elif choice==4:
        p.update_quantity()
    elif choice==5:
        p.search_product()
    elif choice==6:
        print("Thank you for using this program")
        break
    else:
        print("invalid choice")
