
class Flight:
    def __init__(self, flight_number, destination, total_seats):
        self.flight_number = flight_number
        self.destination = destination
        self.total_seats = total_seats
        self.booked_seats = 0

    def book_seat(self):
        if self.booked_seats < self.total_seats:
            self.booked_seats += 1
            print("Seat booked successfully!")
        else:
            print("Sorry! No seats available.")

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def display_info(self):
        print("Flight Number:", self.flight_number)
        print("Destination:", self.destination)
        print("Total Seats:", self.total_seats)
        print("Booked Seats:", self.booked_seats)
        print("Available Seats:", self.available_seats())

flight1 = Flight("AI202", "Mumbai", 3)

flight1.display_info()

flight1.book_seat()
flight1.book_seat()

flight1.display_info()