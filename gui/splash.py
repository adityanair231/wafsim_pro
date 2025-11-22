import tkinter as tk
import time

def show_splash():
    splash = tk.Tk()
    splash.title("Launching WAFSim Pro...")
    splash.geometry("400x200")
    splash.configure(bg="black")

    label = tk.Label(splash, text="🔐 WAFSim Pro", font=("Helvetica", 24), fg="white", bg="black")
    label.pack(expand=True)

    splash.after(2000, splash.destroy)  # Show for 2 seconds
    splash.mainloop()