import datetime

# Room details
rooms = {
    101: {"type": "Single", "price": 1000, "available": True},
    102: {"type": "Double", "price": 1800, "available": True},
    103: {"type": "Suite", "price": 3000, "available": True},
    104: {"type": "Single", "price": 1000, "available": True},
    105: {"type": "Double", "price": 1800, "available": True},
}

# Booking records
bookings = {}

def show_rooms():
    print("\n--- Room Availability ---")
    for room_no, details in rooms.items():
        status = "Available" if details["available"] else "Booked"
        print(f"Room {room_no} | Type: {details['type']} | Price: {details['price']} | Status: {status}")

def book_room():
    show_rooms()
    room_no = int(input("\nEnter room number to book: "))
    if room_no in rooms and rooms[room_no]["available"]:
        name = input("Enter customer name: ")
        days = int(input("Enter number of days: "))
        check_in_date = datetime.date.today()
        check_out_date = check_in_date + datetime.timedelta(days=days)

        bookings[room_no] = {
            "name": name,
            "check_in": check_in_date,
            "check_out": check_out_date,
            "days": days,
            "amount": rooms[room_no]["price"] * days,
            "status": "Booked"
        }
        rooms[room_no]["available"] = False
        print(f"\nRoom {room_no} booked successfully for {name}.")
    else:
        print("Room not available or invalid room number.")

def check_in():
    room_no = int(input("\nEnter room number for check-in: "))
    if room_no in bookings and bookings[room_no]["status"] == "Booked":
        bookings[room_no]["status"] = "Checked-In"
        print(f"Customer {bookings[room_no]['name']} checked into Room {room_no}.")
    else:
        print("No booking found or already checked-in.")

def check_out():
    room_no = int(input("\nEnter room number for check-out: "))
    if room_no in bookings and bookings[room_no]["status"] == "Checked-In":
        bookings[room_no]["status"] = "Checked-Out"
        rooms[room_no]["available"] = True
        print(f"Customer {bookings[room_no]['name']} checked out from Room {room_no}.")
        print(f"Payment Summary: Rs.{bookings[room_no]['amount']} for {bookings[room_no]['days']} days.")
    else:
        print("Room not checked-in or invalid room number.")

def show_bookings():
    print("\n--- Booking Records ---")
    if not bookings:
        print("No bookings yet.")
    else:
        for room_no, details in bookings.items():
            print(f"Room {room_no} | Customer: {details['name']} | Status: {details['status']} | Amount: {details['amount']}")

def main():
    while True:
        print("\n--- Hotel Management Console ---")
        print("1. Show Rooms")
        print("2. Book Room")
        print("3. Check-In")
        print("4. Check-Out")
        print("5. Show Bookings")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_rooms()
        elif choice == "2":
            book_room()
        elif choice == "3":
            check_in()
        elif choice == "4":
            check_out()
        elif choice == "5":
            show_bookings()
        elif choice == "6":
            print("Exiting Hotel Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the program
if __name__ == "__main__":
    main()
