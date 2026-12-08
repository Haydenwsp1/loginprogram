import tkinter as tk
def detailscorrectwindow():

 window2 = tk.PanedWindow()
 window2.title("Your details")
 window2.geometry("500x300")

 title = tk.Label(window2, text="Your details window", font=("Arial", 20))
 title.pack(pady=20)

 text = tk.Label(window2, text="Your password is 12345")
 text.pack()
 window2.mainloop()