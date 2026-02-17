#!/usr/bin/env python3

import tkinter as tk
from tkinter import messagebox
import time

# Function to check alarm
def check_alarm():
    alarm_time = alarm_entry.get()
    while True:
        current_time = time.strftime("%H:%M:%S")
        if current_time == alarm_time:
            messagebox.showinfo("Alarm", "⏰ Wake Up! Alarm Time Reached!")
            break
        root.update()
        time.sleep(1)

# GUI Setup
root = tk.Tk()
root.title("Alarm Clock")
root.geometry("400x200")
root.configure(bg="black")

label = tk.Label(root, text="Set Alarm (HH:MM:SS)", font=("Arial", 14), bg="black", fg="white")
label.pack(pady=10)

alarm_entry = tk.Entry(root, font=("Arial", 14))
alarm_entry.pack(pady=5)

set_button = tk.Button(root, text="Set Alarm", command=check_alarm, bg="green", fg="white")
set_button.pack(pady=10)

root.mainloop()

