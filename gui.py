import tkinter as tk
from tkinter import messagebox
from user import register, login
from event import show_events, book_seats, events
from booking import create_booking

logged_in_user = None  # Global to store current user


# ---------------- Login & Register ----------------
def do_login():
    global logged_in_user
    username = entry_user.get()
    password = entry_pass.get()
    status, msg = login(username, password)
    messagebox.showinfo("Login", msg)
    if status:
        logged_in_user = username
        open_booking_window()


def do_register():
    username = entry_user.get()
    password = entry_pass.get()
    status, msg = register(username, password)
    messagebox.showinfo("Register", msg)


# ---------------- Booking ----------------
def book_ticket(event_id, seat_entry):
    try:
        seats = int(seat_entry.get())
        success, msg = book_seats(event_id, seats)
        if success:
            booking = create_booking(
                logged_in_user,
                events[event_id]["name"],
                seats,
                events[event_id]["time"]
            )
            messagebox.showinfo(
                "Ticket",
                f"✅ Ticket Confirmed!\n"
                f"Movie: {booking['event']}\n"
                f"Seats: {booking['seats']}\n"
                f"Time: {booking['time']}\n"
                f"Booking ID: {booking['id']}"
            )
        else:
            messagebox.showwarning("Booking Failed", msg)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number of seats.")


def open_booking_window():
    booking_win = tk.Toplevel(root)
    booking_win.title("🎟 Booking Menu")

    tk.Label(booking_win, text="Available Movies", font=("Arial", 14, "bold")).pack(pady=10)

    for key, val in events.items():
        frame = tk.Frame(booking_win, pady=5)
        frame.pack()

        tk.Label(frame, text=f"{val['name']} ({val['time']}, {val['seats']} seats left)").grid(row=0, column=0, padx=10)

        seat_entry = tk.Entry(frame, width=5)
        seat_entry.grid(row=0, column=1, padx=5)

        tk.Button(frame, text="Book", command=lambda k=key, e=seat_entry: book_ticket(k, e)).grid(row=0, column=2)


# ---------------- Main Window ----------------
root = tk.Tk()
root.title("🎟 Ticket Booking System")
root.geometry("400x300")

tk.Label(root, text="Welcome to Ticket Booking System", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Username").pack()
entry_user = tk.Entry(root)
entry_user.pack(pady=2)

tk.Label(root, text="Password").pack()
entry_pass = tk.Entry(root, show="*")
entry_pass.pack(pady=2)

tk.Button(root, text="Login", command=do_login, width=15, bg="lightblue").pack(pady=5)
tk.Button(root, text="Register", command=do_register, width=15, bg="lightgreen").pack(pady=5)

root.mainloop()