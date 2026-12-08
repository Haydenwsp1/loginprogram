import tkinter as tk
def detailscorrectwindow():

 window = tk.Tk()
 window.title("Your details")
 window.geometry("500x300")

 title = tk.Label(window, text="Your details window", font=("Arial", 20))
 title.pack(pady=20)

 text = tk.Label(window, text="Your passcorde is 12345")
 text.pack
 window.mainloop()