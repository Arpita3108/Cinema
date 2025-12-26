class Cinema:
    def __init__(self, total_seats=50):
        self.total_seats = total_seats
        self.booked_seats = 0

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def book_tickets(self, count):
        if count <= 0:
            return "Invalid ticket count"

        if count > self.available_seats():
            return "Not enough seats available"

        self.booked_seats += count
        return f"{count} tickets booked successfully"

    def cancel_tickets(self, count):
        if count <= 0 or count > self.booked_seats:
            return "Invalid cancellation"

        self.booked_seats -= count
        return f"{count} tickets cancelled successfully"
