#!/usr/bin/env python3

import tkinter as tk
from time import strftime
from tkinter import messagebox
import datetime

# ---------------- CLOCK FUNCTION ----------------
def update_time():
    current_time = strftime("%H:%M:%S")
    current_date = strftime("%A, %d %B %Y")
    time_label.config(text=current_time)
    date_label.config(text=current_date)
    check_alarm(current_time)
    root.after(1000, update_time)

# ---------------- ALARM FUNCTION ----------------
def set_alarm():
    alarm_time = alarm_entry.get()
    if alarm_time == "":
        messagebox.showwarning("Warning", "Please enter alarm time (HH:MM:SS)")
    else:
        messagebox.showinfo("Alarm Set", f"Alarm set for {alarm_time}")

def check_alarm(current_time):
    alarm_time = alarm_entry.get()
    if alarm_time == current_time:
        messagebox.showinfo("Alarm", "⏰ Wake Up! Alarm Time Reached!")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Digital Clock with Alarm")
root.geometry("500x400")
root.configure(bg="black")

# Time Label
time_label = tk.Label(root, font=("Arial", 50), bg="black", fg="lime")
time_label.pack(pady=10)

# Date Label
date_label = tk.Label(root, font=("Arial", 20), bg="black", fg="white")
date_label.pack(pady=5)

# Alarm Section
alarm_frame = tk.Frame(root, bg="black")
alarm_frame.pack(pady=20)

alarm_label = tk.Label(alarm_frame, text="Set Alarm (HH:MM:SS)", font=("Arial", 14), bg="black", fg="white")
alarm_label.pack()

alarm_entry = tk.Entry(alarm_frame, font=("Arial", 14))
alarm_entry.pack(pady=5)

set_button = tk.Button(alarm_frame, text="Set Alarm", command=set_alarm, bg="green", fg="white")
set_button.pack(pady=5)

# Start clock
update_time()

root.mainloop()

