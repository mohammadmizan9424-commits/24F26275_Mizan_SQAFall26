def issue(seats):
    tickets = {}
    for seat in seats:
        if seat in tickets:
            continue
        else:
            tickets[seat] = len(tickets) + 1
    return tickets

seats = ["A1", " a1 ", "A2", "", None, "A3"]

print("Ouro Festival Ticket Booking System")
print("Booked Seats:", seats)
print("Allocated Tickets:", issue(seats))
