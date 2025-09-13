events = {
    1: {"name": "Avatar", "time": "6PM", "seats": 50},
    2: {"name": "Inception", "time": "9PM", "seats": 40}
}

def show_events():
    for key, val in events.items():
        print(f"{key}. {val['name']} ({val['time']}, {val['seats']} seats left)")

def book_seats(event_id, num_seats):
    if event_id not in events:
        return False, "Invalid event!"
    if events[event_id]["seats"] >= num_seats:
        events[event_id]["seats"] -= num_seats
        return True, f"Booked {num_seats} seats for {events[event_id]['name']}!"
    else:
        return False, "Not enough seats available."

