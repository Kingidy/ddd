import tkinter as tk
from tkinter import messagebox
import math

# --- Calculate Function ---
def calculate():
    try:
        p = float(principal_entry.get())
        r = float(rate_entry.get())
        t = float(time_entry.get())

        # Simple Interest
        simple_interest = (p * r * t) / 100

        # Compound Interest (annual)
        compound_interest = p * math.pow((1 + r / 100), t) - p

        si_result.config(text=f"Simple Interest: {simple_interest:.2f}")
        ci_result.config(text=f"Compound Interest: {compound_interest:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# --- Window Setup ---
root = tk.Tk()
root.title("Interest Calculator App")
root.geometry("350x300")

# --- Labels & Inputs ---
tk.Label(root, text="Principal Amount").pack(pady=5)
principal_entry = tk.Entry(root)
principal_entry.pack()

tk.Label(root, text="Rate of Interest (%)").pack(pady=5)
rate_entry = tk.Entry(root)
rate_entry.pack()

tk.Label(root, text="Time (Years)").pack(pady=5)
time_entry = tk.Entry(root)
time_entry.pack()

# --- Button ---
tk.Button(root, text="Calculate", command=calculate).pack(pady=15)

# --- Results ---
si_result = tk.Label(root, text="Simple Interest: ")
si_result.pack()

ci_result = tk.Label(root, text="Compound Interest: ")
ci_result.pack()

# --- Run App ---
root.mainloop()