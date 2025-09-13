from user import register, login
from event import show_events, book_seats, events
from booking import create_booking

def main():
    print("🎟 Welcome to Ticket Booking System 🎟")

    logged_in_user = None
    while not logged_in_user:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            u = input("Username: ")
            p = input("Password: ")
            status, msg = register(u, p)
            print(msg)

        elif choice == "2":
            u = input("Username: ")
            p = input("Password: ")
            status, msg = login(u, p)
            print(msg)
            if status:
                logged_in_user = u

        elif choice == "3":
            print("Goodbye!")
            return
        else:
            print("Invalid choice!")

    # Booking Menu
    while True:
        print("\n--- Booking Menu ---")
        show_events()
        choice = input("Select event (or 'q' to quit): ")

        if choice.lower() == 'q':
            print("Logged out. Goodbye!")
            break

        try:
            event_id = int(choice)
            seats = int(input("How many seats? "))
            success, msg = book_seats(event_id, seats)
            print(msg)
            if success:
                booking = create_booking(logged_in_user, events[event_id]["name"], seats, events[event_id]["time"])
                print(f"✅ Ticket Confirmed! Booking ID: {booking['id']}")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()

