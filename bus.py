# Bus Reservation System

TOTAL_SEATS = 10
seats = [0] * TOTAL_SEATS   # 0 = Available, 1 = Booked

# Function to display seat layout
def view_seats():
    print("\n--- Seat Layout ---")
    for i in range(TOTAL_SEATS):
        status = "Booked" if seats[i] == 1 else "Available"
        print(f"Seat {i+1}: {status}")

# Function to book a seat
def book_seat():
    seat_no = int(input("Enter seat number to book (1-10): "))
    
    if seat_no < 1 or seat_no > TOTAL_SEATS:
        print("Invalid seat number! Please enter between 1 and 10.")
    elif seats[seat_no - 1] == 1:
        print(f"Seat {seat_no} is already booked!")
    else:
        seats[seat_no - 1] = 1
        print(f"Seat {seat_no} booked successfully!")

# Function to cancel a booking
def cancel_seat():
    seat_no = int(input("Enter seat number to cancel (1-10): "))
    
    if seat_no < 1 or seat_no > TOTAL_SEATS:
        print("Invalid seat number! Please enter between 1 and 10.")
    elif seats[seat_no - 1] == 0:
        print(f"Seat {seat_no} is not booked yet!")
    else:
        seats[seat_no - 1] = 0
        print(f"Booking for Seat {seat_no} cancelled successfully!")

# Main program loop
while True:
    print("\n===== Bus Reservation System =====")
    print("1. View Seat Layout")
    print("2. Book a Seat")
    print("3. Cancel a Booking")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        view_seats()
    elif choice == 2:
        book_seat()
    elif choice == 3:
        cancel_seat()
    elif choice == 4:
        print("Thank you for using Bus Reservation System!")
        break
    else:
        print("Invalid choice! Please select between 1 and 4.")