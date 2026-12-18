
class Electricity:
    e = []

    def create_customer(self):
        customer_no = int(input("Enter customer no: "))
        customer_name = input("Enter customer Name: ")
        unit = float(input("Enter units consumed: "))

        c = {
            "no": customer_no,
            "name": customer_name,
            "unit": unit,
            "bill": 0
        }

        self.e.append(c)
        self.calculate_bill()
        print("Customer added successfully!")

    def calculate_bill(self):
        for i in self.e:
            b = i["unit"]

            if b <= 100:
                bill = b * 2
            elif b <= 300:
                bill = (100 * 2) + ((b - 100) * 3)
            else:
                bill = (100 * 2) + (200 * 3) + ((b - 300) * 5)

            i["bill"] = bill

    def display_bill(self):
        if not self.e:
            print("Empty")
            return

        for i in self.e:
            print(i)

    def update_units(self):
        id = int(input("Enter customer number: "))

        for i in self.e:
            if i["no"] == id:
                u = float(input("Enter new units: "))
                i["unit"] = u
                self.calculate_bill()
                print("Units and bill updated successfully!")
                return

        print("Customer not found!")


ec = Electricity()

while True:
    print("\n1. Create Customer")
    print("2. Calculate Bill")
    print("3. Display Bill")
    print("4. Update Units")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        ec.create_customer()
    elif ch == 2:
        ec.calculate_bill()
        print("Bills calculated successfully!")
    elif ch == 3:
        ec.display_bill()
    elif ch == 4:
        ec.update_units()
    elif ch == 5:
        break
    else:
        print("Invalid choice!")
