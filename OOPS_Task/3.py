
class Movie:
    m = []

    def add_movie(self):
        movie_id = int(input("Enter Movie ID: "))
        movie_name = input("Enter Movie Name: ")
        director = input("Enter Director Name: ")
        genre = input("Enter Genre: ")
        ticket_price = float(input("Enter Ticket Price: "))

        movie = {
            "id": movie_id,
            "name": movie_name,
            "director": director,
            "genre": genre,
            "ticket_price": ticket_price
        }

        self.m.append(movie)
        print("Movie added successfully!")

    def display_movie(self):
        if not self.m:
            print("No movies available!")
            return

        for i in self.m:
            print(i)

    def update_ticket_price(self):
        id = int(input("Enter Movie ID: "))

        for i in self.m:
            if i["id"] == id:
                price = float(input("Enter new ticket price: "))
                i["ticket_price"] = price
                print("Ticket price updated successfully!")
                return

        print("Movie not found!")

    def search_movie(self):
        id = int(input("Enter Movie ID: "))

        for i in self.m:
            if i["id"] == id:
                print("Movie found!")
                print(i)
                return

        print("Movie not found!")

    def movie_details(self):
        id = int(input("Enter Movie ID: "))

        for i in self.m:
            if i["id"] == id:
                print("----- Movie Details -----")
                print("Movie ID:", i["id"])
                print("Movie Name:", i["name"])
                print("Director:", i["director"])
                print("Genre:", i["genre"])
                print("Ticket Price:", i["ticket_price"])
                return

        print("Movie not found!")

    def exit(self):
        print("Exiting Movie Management System!")


M = Movie()

while True:
    print("\n_____ Movie Management System _____")
    print("1. Add Movie")
    print("2. Display Movies")
    print("3. Update Ticket Price")
    print("4. Search Movie")
    print("5. Movie Details")
    print("6. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        M.add_movie()
    elif ch == 2:
        M.display_movie()
    elif ch == 3:
        M.update_ticket_price()
    elif ch == 4:
        M.search_movie()
    elif ch == 5:
        M.movie_details()
    elif ch == 6:
        M.exit()
        break
    else:
        print("Invalid choice!")
