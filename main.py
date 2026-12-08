import tkinter as tk
from tkinter import ttk
import usernamecheck 
import passwordcheck
import detailscorrect
resultswindowtext = ""
usernamecorrect = ""
passwordcorrect = ""
def finalvalidation():
    if passwordcorrect == True and usernamecheck.usernamecorrect == True:
     tk.destroy(window)
     tk.Tk (detailscorrect.detailscorrectwindow())
     resultswindowtext = "Password Correct"
    else: resultswindowtext = "Password Incorrect, Try Again!"
window = tk.Tk()

window.title("Login Page")
window.geometry("500x300")
title = tk.Label(window, text="Login", font=("Arial", 20))
title.pack(pady=20)

usernametext = tk.Label(window, text="Please enter your username:")
usernametext.pack()
usernameentry = tk.Entry(window)
usernameentry.pack()


passwordtext = tk.Label(window,text="Please enter your password")
passwordtext.pack()
passwordentry = tk.Entry(window)
passwordentry.pack()



resultswindow = tk.Label(window, text=resultswindowtext)
resultswindow.pack()

entrybutton = tk.Button(window, text="Check Username and password", command=finalvalidation)
entrybutton.pack()

window.mainloop()
