import random
import os

FLIGHT_FILE = "flights.txt"
BOOKING_FILE = "bookings.txt"

flights = {}
bookings = {}
total_revenue = 0
is_admin_logged_in = False


def load_flights():
    if os.path.exists(FLIGHT_FILE):
        with open(FLIGHT_FILE, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 7:
                    flight_id = data[0]

                    flights[flight_id] = {
                        "airline": data[1],
                        "departure": data[2],
                        "destination": data[3],
                        "total_seats": int(data[4]),
                        "available_seats": int(data[5]),
                        "price": float(data[6])
                    }


def save_flights():
    with open(FLIGHT_FILE, "w") as file:
        for fid, f in flights.items():
            file.write(
                f"{fid}|{f['airline']}|{f['departure']}|{f['destination']}|{f['total_seats']}|{f['available_seats']}|{f['price']}\n"
            )


def load_bookings():
    global total_revenue

    if os.path.exists(BOOKING_FILE):

        with open(BOOKING_FILE, "r") as file:

            for line in file:

                data = line.strip().split("|")

                if len(data) == 7:

                    booking_id = data[0]

                    bookings[booking_id] = {
                        "name": data[1],
                        "age": int(data[2]),
                        "flight_id": data[3],
                        "tickets": int(data[4]),
                        "cost": float(data[5])
                    }

                    total_revenue += float(data[5])


def save_bookings():

    with open(BOOKING_FILE, "w") as file:

        for bid, b in bookings.items():

            file.write(
                f"{bid}|{b['name']}|{b['age']}|{b['flight_id']}|{b['tickets']}|{b['cost']}|ACTIVE\n"
            )


def generate_booking_id():

    while True:

        booking = "BK" + str(random.randint(1000, 9999))

        if booking not in bookings:
            return booking


def admin_login():

    global is_admin_logged_in

    password = input("Enter Admin Password: ")

    if password == "admin123":
        is_admin_logged_in = True
        print("Login Successful.")

    else:
        print("Wrong Password.")


def admin_logout():

    global is_admin_logged_in

    is_admin_logged_in = False

    print("Logged Out Successfully.")


def add_flight():

    if not is_admin_logged_in:
        print("Login as Admin First.")
        return

    flight_id = input("Flight ID: ").upper()

    if flight_id in flights:
        print("Flight Already Exists.")
        return

    airline = input("Airline Name: ")
    departure = input("Departure City: ")
    destination = input("Destination City: ")

    try:

        seats = int(input("Total Seats: "))
        price = float(input("Ticket Price: "))

    except:

        print("Invalid Input.")
        return

    flights[flight_id] = {

        "airline": airline,
        "departure": departure,
        "destination": destination,
        "total_seats": seats,
        "available_seats": seats,
        "price": price
    }

    save_flights()

    print("Flight Added Successfully.")


def update_flight():

    if not is_admin_logged_in:
        print("Login as Admin First.")
        return

    flight_id = input("Flight ID: ").upper()

    if flight_id not in flights:
        print("Flight Not Found.")
        return

    flight = flights[flight_id]

    print("\nLeave Blank to Keep Old Value\n")

    airline = input(f"Airline ({flight['airline']}): ")
    departure = input(f"Departure ({flight['departure']}): ")
    destination = input(f"Destination ({flight['destination']}): ")

    if airline:
        flight["airline"] = airline

    if departure:
        flight["departure"] = departure

    if destination:
        flight["destination"] = destination

    save_flights()

    print("Flight Updated Successfully.")


def delete_flight():

    if not is_admin_logged_in:
        print("Login as Admin First.")
        return

    flight_id = input("Flight ID: ").upper()

    if flight_id not in flights:
        print("Flight Not Found.")
        return

    del flights[flight_id]

    save_flights()

    print("Flight Deleted Successfully.")


def display_flights():

    if not flights:

        print("No Flights Available.")
        return

    print("\n" + "-" * 90)

    print(f"{'ID':<10}{'Airline':<20}{'Route':<30}{'Seats':<10}{'Price'}")

    print("-" * 90)

    for fid, flight in flights.items():

        route = flight["departure"] + " -> " + flight["destination"]

        print(
            f"{fid:<10}"
            f"{flight['airline']:<20}"
            f"{route:<30}"
            f"{flight['available_seats']:<10}"
            f"${flight['price']}"
        )
def search_flight():

    if not flights:
        print("No Flights Available.")
        return

    print("\n1. Search by Flight ID")
    print("2. Search by Destination City")

    choice = input("Enter Choice: ")

    if choice == "1":

        flight_id = input("Enter Flight ID: ").upper()

        if flight_id in flights:

            flight = flights[flight_id]

            print("\nFlight Found")
            print("-" * 50)
            print("Flight ID :", flight_id)
            print("Airline :", flight["airline"])
            print("Departure :", flight["departure"])
            print("Destination :", flight["destination"])
            print("Available Seats :", flight["available_seats"])
            print("Ticket Price :", flight["price"])

        else:
            print("Flight Not Found.")

    elif choice == "2":

        city = input("Enter Destination City: ").lower()

        found = False

        for fid, flight in flights.items():

            if flight["destination"].lower() == city:

                found = True

                print("-" * 50)
                print("Flight ID :", fid)
                print("Airline :", flight["airline"])
                print("Route :", flight["departure"], "->", flight["destination"])
                print("Available Seats :", flight["available_seats"])
                print("Price :", flight["price"])

        if not found:
            print("No Flight Found.")

    else:
        print("Invalid Choice.")


def book_ticket():

    global total_revenue

    if not flights:
        print("No Flights Available.")
        return

    passenger = input("Passenger Name: ")

    try:

        age = int(input("Passenger Age: "))

        flight_id = input("Flight ID: ").upper()

        tickets = int(input("Number of Tickets: "))

    except ValueError:

        print("Invalid Input.")
        return

    if flight_id not in flights:

        print("Flight Not Found.")
        return

    if tickets <= 0:

        print("Invalid Number Of Tickets.")
        return

    flight = flights[flight_id]

    if tickets > flight["available_seats"]:

        print("Seats Not Available.")
        return

    total_cost = tickets * flight["price"]

    booking_id = generate_booking_id()

    bookings[booking_id] = {

        "name": passenger,
        "age": age,
        "flight_id": flight_id,
        "tickets": tickets,
        "cost": total_cost

    }

    flight["available_seats"] -= tickets

    total_revenue += total_cost

    save_flights()
    save_bookings()

    print("\nBooking Successful")
    print("-" * 40)
    print("Booking ID :", booking_id)
    print("Passenger :", passenger)
    print("Flight ID :", flight_id)
    print("Tickets :", tickets)
    print("Total Cost : $", total_cost)


def view_all_bookings():

    if not bookings:

        print("No Bookings Available.")
        return

    print("\n========== ALL BOOKINGS ==========\n")

    for booking_id, booking in bookings.items():

        print("Booking ID :", booking_id)
        print("Passenger :", booking["name"])
        print("Age :", booking["age"])
        print("Flight ID :", booking["flight_id"])
        print("Tickets :", booking["tickets"])
        print("Total Cost : $", booking["cost"])
        print("-" * 50)
        
def cancel_booking():

    global total_revenue

    if not bookings:

        print("No Bookings Available.")
        return

    booking_id = input("Enter Booking ID: ").upper()

    if booking_id not in bookings:

        print("Booking Not Found.")
        return

    booking = bookings[booking_id]

    flight_id = booking["flight_id"]

    if flight_id in flights:

        flights[flight_id]["available_seats"] += booking["tickets"]

    total_revenue -= booking["cost"]

    del bookings[booking_id]

    save_flights()
    save_bookings()

    print("Booking Cancelled Successfully.")


def generate_report():

    print("\n========== SYSTEM REPORT ==========\n")

    print("Total Flights :", len(flights))
    print("Total Bookings :", len(bookings))
    print("Total Revenue : $", total_revenue)

    total_available = 0

    for flight in flights.values():

        total_available += flight["available_seats"]

    print("Available Seats :", total_available)


def sort_flights_by_price():

    if not flights:

        print("No Flights Available.")
        return

    sorted_list = sorted(
        flights.items(),
        key=lambda x: x[1]["price"]
    )

    print("\n====== Flights Sorted By Ticket Price ======\n")

    print(f"{'ID':<10}{'Airline':<20}{'Price'}")
    print("-" * 45)

    for fid, flight in sorted_list:

        print(
            f"{fid:<10}"
            f"{flight['airline']:<20}"
            f"${flight['price']}"
        )


def main():

    load_flights()
    load_bookings()

    while True:

        print("\n")
        print("=" * 50)
        print("     FLIGHT RESERVATION SYSTEM")
        print("=" * 50)

        print("1. Admin Login")
        print("2. Admin Logout")
        print("3. Add Flight")
        print("4. Update Flight")
        print("5. Delete Flight")
        print("6. Display Flights")
        print("7. Search Flight")
        print("8. Book Ticket")
        print("9. View All Bookings")
        print("10. Cancel Booking")
        print("11. Generate Report")
        print("12. Sort Flights By Price")
        print("13. Exit")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            admin_login()

        elif choice == "2":
            admin_logout()

        elif choice == "3":
            add_flight()

        elif choice == "4":
            update_flight()

        elif choice == "5":
            delete_flight()

        elif choice == "6":
            display_flights()

        elif choice == "7":
            search_flight()

        elif choice == "8":
            book_ticket()

        elif choice == "9":
            view_all_bookings()

        elif choice == "10":
            cancel_booking()

        elif choice == "11":
            generate_report()

        elif choice == "12":
            sort_flights_by_price()

        elif choice == "13":

            save_flights()
            save_bookings()

            print("\nThank You For Using Flight Reservation System.")
            break

        else:
            print("Invalid Choice. Please Try Again.")


if __name__ == "__main__":
    main()
    