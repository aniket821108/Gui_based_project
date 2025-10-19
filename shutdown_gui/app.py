from tkinter import *
from tkinter import messagebox
import os

# ----- Functions -----
def restart():
    confirm = messagebox.askyesno("Confirm Restart", "Are you sure you want to restart your computer?")
    if confirm:
        os.system("shutdown /r /t 1")

def restart_time():
    confirm = messagebox.askyesno("Confirm Timed Restart", "Restart in 20 seconds?")
    if confirm:
        os.system("shutdown /r /t 20")

def logout():
    confirm = messagebox.askyesno("Confirm Logoff", "Are you sure you want to log off?")
    if confirm:
        os.system("shutdown -l")

def shutdown():
    confirm = messagebox.askyesno("Confirm Shutdown", "Are you sure you want to shut down?")
    if confirm:
        os.system("shutdown /s /t 20")

def cancel_shutdown():
    os.system("shutdown /a")
    messagebox.showinfo("Cancelled", "Scheduled shutdown/restart has been cancelled.")

# ----- GUI Setup -----
St = Tk()
St.title("System Power Controller")
St.geometry("500x550")
St.config(bg="#cfe2f3")

title_label = Label(St, text="System Control Panel", font=("Times New Roman", 24, "bold"), bg="#cfe2f3", fg="#0b5394")
title_label.pack(pady=20)

# Buttons
RS_button = Button(St, text="Restart Now", font=("Times New Roman", 16, "bold"),
                   relief=RAISED, cursor="hand2", command=restart)
RS_button.pack(pady=10, ipadx=20, ipady=5)

RST_button = Button(St, text="Restart in 20s", font=("Times New Roman", 16, "bold"),
                    relief=RAISED, cursor="hand2", command=restart_time)
RST_button.pack(pady=10, ipadx=20, ipady=5)

S_button = Button(St, text="Shutdown (20s)", font=("Times New Roman", 16, "bold"),
                  relief=RAISED, cursor="hand2", command=shutdown)
S_button.pack(pady=10, ipadx=20, ipady=5)

LG_button = Button(St, text="Log Off", font=("Times New Roman", 16, "bold"),
                   relief=RAISED, cursor="hand2", command=logout)
LG_button.pack(pady=10, ipadx=20, ipady=5)

Cancel_button = Button(St, text="Cancel Shutdown/Restart", font=("Times New Roman", 16, "bold"),
                       bg="#e06666", fg="white", relief=RAISED, cursor="hand2", command=cancel_shutdown)
Cancel_button.pack(pady=20, ipadx=20, ipady=5)

footer = Label(St, text="⚠️ Use responsibly. Actions affect your whole system.", 
               bg="#cfe2f3", fg="#990000", font=("Arial", 10, "italic"))
footer.pack(side=BOTTOM, pady=15)

St.mainloop()
