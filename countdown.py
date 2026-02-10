
import tkinter as tk

from datetime import datetime

def start_countdown():

    target_date = date_entry.get() 

    target_time = time_entry.get()     

    target_datetime = datetime.strptime(
        target_date + " " + target_time,
        "%Y-%m-%d %H:%M:%S"
    )

    update_timer(target_datetime)

def update_timer(target_datetime):

    now = datetime.now()

    remaining = target_datetime - now

    if remaining.total_seconds() <= 0:
        timer_label.config(text="🎉 Time Finished!")
        return

    days = remaining.days

    hours, remainder = divmod(remaining.seconds, 3600)

    minutes, seconds = divmod(remainder, 60)

    timer_label.config(
        text=f"{days} Days {hours:02d}:{minutes:02d}:{seconds:02d}"
    )

    window.after(1000, update_timer, target_datetime)

window = tk.Tk()
window.title("Countdown Timer")
window.geometry("400x300")


title_label = tk.Label(
    window,
    text="⏳ Countdown Timer",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=10)


date_label = tk.Label(window, text="Date (YYYY-MM-DD)")
date_label.pack()

date_entry = tk.Entry(window)
date_entry.pack()


time_label = tk.Label(window, text="Time (HH:MM:SS)")
time_label.pack()

time_entry = tk.Entry(window)
time_entry.pack()



start_button = tk.Button(
    window,
    text="Start Countdown",
    command=start_countdown
)
start_button.pack(pady=10)


timer_label = tk.Label(
    window,
    text="0 Days 00:00:00",
    font=("Arial", 16)
)
timer_label.pack(pady=10)



window.mainloop()

