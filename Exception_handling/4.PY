
class SeatNotAvailableError(Exception):
    pass

class InvalidAgeError(Exception):
    pass

class InvalidBookingError(Exception):
    pass

class Railway:
    def __init__(self, seats):
        self.seats = seats
        self.bookings = {}
    def book_ticket(self, booking_id, name, age, count):
        try:
            if booking_id in self.bookings:
                raise InvalidBookingError("Booking ID already exists")
            if age < 1 or age > 120:
                raise InvalidAgeError("Invalid passenger age")
            if count <= 0:
                raise ValueError("Seat count must be positive")
            if count > self.seats:
                raise SeatNotAvailableError("Not enough seats")
            self.seats -= count
            self.bookings[booking_id] = (name, age, count)
        except (InvalidAgeError, ValueError,
                SeatNotAvailableError, InvalidBookingError) as e:
            print("Booking Error:", e)
            raise
        else:
            print("Ticket booked successfully!")
        finally:
            print("Booking process completed")
try:
    train = Railway(10)

    bid = input("Enter booking ID: ")
    name = input("Enter passenger name: ")
    age = int(input("Enter age: "))
    count = int(input("Enter seats: "))
    train.book_ticket(bid, name, age, count)
except ValueError:
    print("Please enter valid numeric details")
except (SeatNotAvailableError, InvalidAgeError,
        InvalidBookingError):
    print("Booking unsuccessful")
finally:
    print("Thank you for using Railway Reservation")
