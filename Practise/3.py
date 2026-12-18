
def  Check_Available_Tickets(tickets):
    print("Available Tickets:",tickets)
def Book_Tickets(tickets):
    n=int(input("Enter number of tickets:"))
    if n <=0:
        raise ValueError
    elif n>tickets:
        print("Not enough tickets!")
    else:
        tickets-=n
        print("Booking successful!")
    return tickets
def Cancel_Tickets(tickets):
    p=int(input("Enter number of tickets to cancel:"))
    if p>0:
        tickets+=p
        print("Cancellation Succesful!")
    else:
        raise ValueError
    return tickets
def Exit():
    print("Thankyou for using!")
try:
    tickets = 20
    pin = 5678
    for i in range(3):
        p=int(input("Enter your pin:"))
        if p!=pin:
            print('Incorrect PIN')
            if i==2:
                print("Blocked!")
        else:
            print("\nCheck_Tickets\nBook_Tickets\nCancel_Tickets\nExit\n")
            while True:
                c=int(input("Enter your choice:"))
                match c:
                    case 1:Check_Available_Tickets(tickets)
                    case 2:tickets=Book_Tickets(tickets)
                    case 3:tickets = Cancel_Tickets(tickets)
                    case 4:
                           Exit()
                           break
                    case _:print("Invalid choice!")
            break
except ValueError:
    print("Enter correct value!")
