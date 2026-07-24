# Movie Ticket Booking System
'''
1. Show Available Seats
2. Book Ticket
3. Cancel Ticket
4. View Booked Seats
5. Exit
'''

# Define total seats available in the theater
total_seats = [101, 102, 103, 104, 105, 106, 107, 108, 109, 110]
tickets = []

def showavailableseats():
    print("\n--- Available Seats ---")
    available = [seat for seat in total_seats if not any(t["Seat"] == seat for t in tickets)]
    
    if not available:
        print("Housefull! No seats available.")
    else:
        print("Available Seat Numbers:", available)

def bookticket():
    showavailableseats()
    seat_no = int(input("\nEnter Seat Number to Book: "))
    
    # Check if seat number is valid
    if seat_no not in total_seats:
        print("Invalid Seat Number!")
        return

    # Check if seat is already booked
    for ticket in tickets:
        if ticket["Seat"] == seat_no:
            print("Sorry, this seat is already booked!")
            return

    name = input("Enter Customer Name: ")
    movie = input("Enter Movie Name: ")

    ticket = {
        "Seat": seat_no,
        "Name": name,
        "Movie": movie
    }
    
    tickets.append(ticket)
    print("Ticket booked successfully!")

def viewbookedseats():
    if len(tickets) == 0:
        print("\nNo tickets booked yet.")
        return
    
    print("\n--- Booked Ticket Details ---")
    for ticket in tickets:
        print("Seat No: ", ticket["Seat"], "|", "Name: ", ticket["Name"], "|", "Movie: ", ticket["Movie"])

def cancelticket():
    seat_no = int(input("Enter Seat Number to cancel booking: "))

    for ticket in tickets:
        if ticket["Seat"] == seat_no:
            tickets.remove(ticket)
            print("Ticket cancelled successfully!")
            return
            
    print("No booking found for this Seat Number.")

# Main Loop
while True:
    print("\n====== Movie Ticket Booking System ======")
    print("1. Show Available Seats\n2. Book Ticket\n3. Cancel Ticket\n4. View Booked Seats\n5. Exit")
    
    try:
        choice = int(input("Enter your choice number: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == 1:
        showavailableseats()
    elif choice == 2:
        bookticket()
    elif choice == 3:
        cancelticket()
    elif choice == 4:
        viewbookedseats()
    elif choice == 5:
        print("Thank you for using our booking system!")
        break
    else:
        print("Invalid Choice")