class Product:
    p=[]
    def add_product(self):
        product_id = int(input("Enter ID:"))
        product_name = input("Enter product name:")
        category = input("Enter category:")
        price = float(input("Enter price:"))
        quantity=int(input("Enter quantity:"))
        product={
            "id":product_id,
            "name":product_name,
            "category":category,
            "price":price,
            "quantity":quantity
        }
        self.p.append(product)
        print("Product added successfully!")
    def display_product(self):
        if not self.p:
            print("Empty")
            return
        for i in self.p:
            print(i)
    def update_price(self):
        id=int(input("Enter product ID:"))
        for i in self.p:
            if i["id"]==id:
                pr=float(input("Enter new price:"))
                i["price"]=pr
                return
        print("Product not found!")
    def update_quantity(self):
        id = int(input("Enter product ID:"))
        for i in self.p:
            if i["id"] == id:
                pr = int(input("Enter updated quantity:"))
                i["quantity"] = pr
                return
        print("Product not found!")
    def search_product(self):
        id = int(input("Enter product ID:"))
        for i in self.p:
            if i["id"] == id:
                print(i)
                return
        print("Product not found!")

P=Product()
while True:
    print("_________ Product Management System__________")
    print("1.Add Product")
    print("2.Display Product")
    print("3.Update Price")
    print("4.Update quantity")
    print("5.Search Product")
    print("6.Exit")
    ch=int(input("Enter choice:"))
    if ch==1:
        P.add_product()
    elif ch==2:
        P.display_product()
    elif ch==3:
        P.update_price()
    elif ch==4:
        P.update_quantity()
    elif ch==5:
        P.search_product()
    elif ch==6:
        break
    else:
        print("Invalid Choice!")






