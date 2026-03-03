from tkinter import *
from tkinter import ttk
import csv
import subprocess

member_csv = 'DB\\member.csv'
book_csv = 'DB\\books.csv'
checout_csv ='DB\\chekout.csv'

with open(member_csv,'r',newline='') as file:
    read = csv.DictReader(file)
    rows = []
    for lenth in read:
        rows.append(lenth)

with open(checout_csv,'r',newline='') as file:
    read = csv.DictReader(file)
    checkout = []
    for lenth in read:
        checkout.append(lenth)

with open(book_csv,'r',newline='') as file:
    read = csv.DictReader(file)
    book = []
    for lenth in read:
        book.append(lenth)

availablebook = len(book)-len(checkout)
if availablebook <=0:
    availablebook = 0

def open_member():
    window.destroy()
    subprocess.Popen(["python", "windows\\member.py"])

def open_book():
    window.destroy()
    subprocess.Popen(["python", "windows\\books.py"])
def open_checkout():
    window.destroy()
    subprocess.Popen(["python", "windows\\checkout.py"])


        


window = Tk()
window.geometry("900x600")
window.title("LIBRARY SYSTEM")

#  side bar
#--------------------------------------------------------------------------------

side_frame = Frame(window,width = 250,height = 600, bg = "green")

side_title = Label(side_frame,text = "LIBRARY",
                   font=('arial',30,'bold'),
                   fg = "white",bg = "green").pack(pady = 10,padx = 10)

#---------------------Side Bar Buttons---------------------------------------
mem_button = Button(side_frame,
                    text = "Members",
                    width = 20,
                    font = ('ELEPHNT',15,'bold'),
                    command=open_member).pack(padx = 5,pady = 10,)

books_button = Button(side_frame,
                    text = "Books",
                    width = 20,
                    font = ('ELEPHNT',15,'bold'),
                    command=open_book).pack(padx = 5, pady = 10)

checkout_button = Button(side_frame,
                    text = "Check out books",
                    width = 20,
                    font = ('ELEPHNT',15,'bold'),
                    command=open_checkout).pack(padx = 5, pady = 10)
side_frame.pack(side=LEFT, fill=Y)

# Dassbar
#--------------------------------------------------------------------------------

dass_frame = Frame(window, width = 650, height = 600,bg = "black")

frame1 = Frame(dass_frame,width = 325,height = 300,bd=2,relief="groove")

tbooks_label1 = Label(frame1,
                     text = str(len(book)),
                     font = ('arial',30,'bold'))
tbooks_label1.place(relx=0.5, rely=0.4, anchor="center")
tbooks_label = Label(frame1,
                     text = "Total books",
                     font = ('arial',10,'bold')).place(relx=0.5, rely=0.6, anchor="center")
frame1.grid(row=0, column=0, sticky="nsew")

frame2 = Frame(dass_frame,width = 325,height = 300,bd=2,relief="groove")

ibooks_label1 = Label(frame2,
                     text = str(len(checkout)),
                     font = ('arial',30,'bold')).place(relx=0.5, rely=0.4, anchor="center")


ibooks_label = Label(frame2,
                     text = "Issued books",
                     font = ('arial',10,'bold'),
                     width = 15).place(relx=0.5, rely=0.6, anchor="center")

frame2.grid(row=0, column=1, sticky="nsew")

frame3 = Frame(dass_frame,width = 325,height = 300,bd=2,relief="groove")

availbooks_label1 = Label(frame3,
                         text = str(availablebook),
                         font = ('arial',30,'bold')).place(relx=0.5, rely=0.4, anchor="center")

availbooks_label = Label(frame3,
                         text = "Available books",
                         font = ('arial',10,'bold'),
                         width = 15).place(relx=0.5, rely=0.6, anchor="center")

frame3.grid(row=1, column=0, sticky="nsew")

frame4 = Frame(dass_frame,width = 325,height = 300,bd=2,relief="groove")

tmember_label = Label(frame4,
                      text = str(len(rows)),
                      font = ('arial',30,'bold')).place(relx=0.5, rely=0.4, anchor="center",)

tmember_label = Label(frame4,
                      text = "Total members",
                      font = ('arial',10,'bold'),
                      width = 15).place(relx=0.5, rely=0.6, anchor="center")
frame4.grid(row=1, column=1, sticky="nsew")


dass_frame.grid_rowconfigure(0, weight=1, uniform="row")
dass_frame.grid_rowconfigure(1, weight=1, uniform="row")
dass_frame.grid_columnconfigure(0, weight=1, uniform="col")
dass_frame.grid_columnconfigure(1, weight=1, uniform="col")



dass_frame.pack(side = RIGHT, fill = BOTH , expand = True)
window.mainloop()
