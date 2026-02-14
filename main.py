import tkinter as tk
from database import connect
from login import login_screen
from patient import patient_window
from doctor import doctor_window
from appointment import appointment_window
from billing import billing_window

def dashboard():
    tk.Button(root, text="Patients", width=20, command=lambda: patient_window(root)).pack(pady=5)
    tk.Button(root, text="Doctors", width=20, command=lambda: doctor_window(root)).pack(pady=5)
    tk.Button(root, text="Appointments", width=20, command=lambda: appointment_window(root)).pack(pady=5)
    tk.Button(root, text="Billing", width=20, command=lambda: billing_window(root)).pack(pady=5)

root = tk.Tk()
root.title("Hospital Management System")

connect()
login_screen(root, dashboard)

root.mainloop()
