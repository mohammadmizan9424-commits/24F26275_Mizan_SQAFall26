def issue(seats):
    tickets = {}
    
    for raw in seats:
        if not isinstance(raw, str):
            continue
        else:
            seat = raw.strip().upper()
            
            if seat == "":
                continue
            else:
                if seat in tickets:
                    continue
                else:
                    tickets[seat] = len(tickets) + 1

    return tickets


seats = [None]

print("Ouro Festival Ticket Booking System")
print("Booked Seats:", seats)
print("Allocated Tickets:", issue(seats))
