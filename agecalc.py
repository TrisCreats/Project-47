import tkinter as tk
from tkinter import messagebox
from datetime import date


def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        birth_date = date(year, month, day)
        today = date.today()

        age_years = today.year - birth_date.year

        # Adjust if birthday hasn't occurred yet this year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age_years -= 1

        result_label.config(
            text=f"Present Age: {age_years} years"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid date."
        )


# Main Window
root = tk.Tk()
root.title("Age Calculator App")
root.geometry("400x300")
root.resizable(False, False)

# Heading
title_label = tk.Label(
    root,
    text="Age Calculator",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

# Day Input
tk.Label(root, text="Day").pack()
day_entry = tk.Entry(root)
day_entry.pack(pady=5)

# Month Input
tk.Label(root, text="Month").pack()
month_entry = tk.Entry(root)
month_entry.pack(pady=5)

# Year Input
tk.Label(root, text="Year").pack()
year_entry = tk.Entry(root)
year_entry.pack(pady=5)

# Calculate Button
calc_btn = tk.Button(
    root,
    text="Calculate Age",
    command=calculate_age,
    bg="lightblue"
)
calc_btn.pack(pady=15)

# Result Label
result_label = tk.Label(
    root,
    text="Present Age: ",
    font=("Arial", 12, "bold")
)
result_label.pack()

root.mainloop()