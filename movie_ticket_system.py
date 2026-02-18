#4. movie_ticket_system.py

def book_seat(booked_seats, seat_number, total_seats):
    if seat_number < 1 or seat_number > total_seats:
        print("Invalid seat number.")
    elif seat_number in booked_seats:
        print("Seat already booked.")
    else:
        booked_seats.append(seat_number)
    return booked_seats


def cancel_seat(booked_seats, seat_number):
    if seat_number in booked_seats:
        booked_seats.remove(seat_number)
    else:
        print("Seat not booked yet.")
    return booked_seats


def available_seats(total_seats, booked_seats):
    return [seat for seat in range(1, total_seats + 1) if seat not in booked_seats]


if __name__ == "__main__":
    total_seats = 10
    booked_seats = [2, 5, 7]

    booked_seats = book_seat(booked_seats, 3, total_seats)
    booked_seats = cancel_seat(booked_seats, 5)

    print("Available seats:", available_seats(total_seats, booked_seats))
