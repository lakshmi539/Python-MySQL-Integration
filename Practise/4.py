def add(cart):
    item=input("Enter item name:")
    try:
        price=float(input("Enter price:"))
        cart.append((item, price))
    except ValueError:
        print("Invalid Price!")

def remove(cart):
    item=input("Enter item to remove:")
    for i in cart:
        if i[0] == item:
            cart.remove(i)
            print("Item removed")
            return
    print("Not found")
def view(cart):
    if not cart:
        print("Empty cart")
    else:
            print(cart)
def total(cart):
    t=0
    for item,price in cart:
        t+=price
    return t
def exit():
    print('Thankyou!')
try:
    cart=[]
    while True:
        print("\n1.Add Item\n2.Remove Item\n3.View Cart\n4.Calculate Total\n5.Exit\n")
        c=int(input("Enter your choice:"))
        match c:
            case 1:
                add(cart)
            case 2:
                remove(cart)
            case 3:
                view(cart)
            case 4:
                print("Total:",total(cart))
            case 5:
                exit()
                break
            case _:
                print("Invalid Choice!")


except Exception:
    print("Invalid Price!")