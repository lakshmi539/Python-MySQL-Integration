class Shopping:
    s = []

    def add_product(self):
        product_id = int(input("Enter ID: "))
        product_name = input("Enter product name: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        sh = {
            "id": product_id,
            "name": product_name,
            "price": price,
            "quantity": quantity
        }
        self.s.append(sh)
        print("Product added successfully!")

    def calculate_total(self):
        total = 0
        for i in self.s:
            total += i["price"] * i["quantity"]
        print("Total Amount:", total)
        return total

    def discount(self):
        total = self.calculate_total()
        if total >= 10000:
            dis = 20 / 100
        elif total >= 5000:
            dis = 10 / 100
        elif total >= 2000:
            dis = 5 / 100
        else:
            dis = 0
        return dis

    def generate_bill(self, dis, total):
        print("\n----- Shopping Bill -----")
        print("Total Amount: ₹", total)
        print("Discount:", dis * 100, "%")

        discount_amount = dis * total
        final_amount = total - discount_amount

        print("Discount Amount: ₹", discount_amount)
        print("Final Amount: ₹", final_amount)

    def exit(self):
        print("Exiting Shopping Cart Management System!")
S = Shopping()

while True:
    print("\n_____ Shopping Cart Management System _____")
    print("1. Add Product")
    print("2. Calculate Total")
    print("3. Calculate Discount")
    print("4. Generate Bill")
    print("5. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        S.add_product()
    elif ch == 2:
        S.calculate_total()
    elif ch == 3:
        dis = S.discount()
        print("Discount:", dis * 100, "%")
    elif ch == 4:
        total = S.calculate_total()
        dis = S.discount()
        S.generate_bill(dis, total)
    elif ch == 5:
        S.exit()
        break
    else:
        print("Invalid Choice!")
