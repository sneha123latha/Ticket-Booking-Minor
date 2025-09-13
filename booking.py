import random
import json
import os
from datetime import datetime

BOOKINGS_FILE = "data/bookings.json"

def load_bookings():
    if not os.path.exists(BOOKINGS_FILE):
        return []
    with open(BOOKINGS_FILE, "r") as f:
        return json.load(f)

def save_bookings(bookings):
    with open(BOOKINGS_FILE, "w") as f:
        json.dump(bookings, f, indent=4)

def create_booking(username, event_name, num_seats, time):
    bookings = load_bookings()
    booking_id = random.randint(1000, 9999)
    booking = {
        "id": booking_id,
        "user": username,
        "event": event_name,
        "seats": num_seats,
        "time": time,
        "date": str(datetime.now())
    }
    bookings.append(booking)
    save_bookings(bookings)
    return booking
