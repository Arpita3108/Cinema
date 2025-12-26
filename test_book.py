from book import Cinema

def test_initial_seats():
    cinema = Cinema(100)
    assert cinema.available_seats() == 100

def test_ticket_booking():
    cinema = Cinema(50)
    result = cinema.book_tickets(5)
    assert result == "5 tickets booked successfully"
    assert cinema.available_seats() == 45

def test_overbooking():
    cinema = Cinema(10)
    result = cinema.book_tickets(20)
    assert result == "Not enough seats available"

def test_cancel_ticket():
    cinema = Cinema(20)
    cinema.book_tickets(5)
    result = cinema.cancel_tickets(3)
    assert result == "3 tickets cancelled successfully"
    assert cinema.available_seats() == 18

def test_invalid_booking():
    cinema = Cinema()
    assert cinema.book_tickets(-1) == "Invalid ticket count"
